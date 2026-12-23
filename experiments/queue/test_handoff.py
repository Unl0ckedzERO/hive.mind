"""HM-03 synthetic handoff experiment. Run directly with Python 3.9+."""
import sqlite3
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Barrier


class QueueTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "test.db"
        self.db = sqlite3.connect(self.path, isolation_level=None)
        self.addCleanup(self.db.close)
        self.db.execute("""CREATE TABLE jobs(
            id TEXT PRIMARY KEY, worker TEXT, epoch INTEGER DEFAULT 0,
            expiry INTEGER, result TEXT, reviewer TEXT)""")
        self.enqueue("demo")

    def enqueue(self, key):
        self.db.execute("INSERT OR IGNORE INTO jobs(id) VALUES(?)", (key,))

    def claim(self, worker, now):
        # Serialize claim and epoch lookup across independent connections.
        db = sqlite3.connect(self.path, timeout=10)
        try:
            with db:
                changed = db.execute("""UPDATE jobs SET worker=?, epoch=epoch+1,
                    expiry=? WHERE id='demo' AND result IS NULL
                    AND (worker IS NULL OR expiry<=?)""", (worker, now + 10, now))
                if changed.rowcount:
                    return db.execute("SELECT epoch FROM jobs WHERE id='demo'").fetchone()[0]
        finally:
            db.close()

    def finish(self, worker, epoch, now):
        return self.db.execute("""UPDATE jobs SET result='sample'
            WHERE id='demo' AND worker=? AND epoch=? AND expiry>?
            AND result IS NULL""", (worker, epoch, now)).rowcount

    def review(self, reviewer):
        return self.db.execute("""UPDATE jobs SET reviewer=? WHERE id='demo'
            AND worker<>? AND result IS NOT NULL AND reviewer IS NULL""",
                               (reviewer, reviewer)).rowcount

    def test_duplicate_delivery(self):
        baseline = ["demo", "demo"]
        self.assertEqual(len(baseline), 2)
        self.enqueue("demo")
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM jobs").fetchone()[0], 1)

    def test_simultaneous_claims(self):
        start = Barrier(30, timeout=15)

        def compete(i):
            start.wait()
            return self.claim(str(i), 0)

        with ThreadPoolExecutor(max_workers=30) as pool:
            results = list(pool.map(compete, range(30)))
        self.assertEqual(results.count(1), 1)
        self.assertEqual(results.count(None), 29)

    def test_interruption(self):
        first = self.claim("a", 0)
        self.assertIsNone(self.claim("b", 9))
        self.assertEqual(self.finish("a", first, 10), 0)
        second = self.claim("b", 10)
        self.assertEqual(second, 2)
        self.assertEqual(self.finish("a", first, 11), 0)
        self.assertEqual(self.finish("b", second, 11), 1)
        self.assertEqual(self.finish("b", second, 12), 0)
        self.assertIsNone(self.claim("c", 30))

    def test_same_worker_new_epoch(self):
        old = self.claim("a", 0)
        new = self.claim("a", 11)
        self.assertEqual(self.finish("a", old, 12), 0)
        self.assertEqual(self.finish("a", new, 12), 1)

    def test_review(self):
        epoch = self.claim("a", 0)
        self.assertEqual(self.review("b"), 0)
        self.assertEqual(self.finish("a", epoch, 1), 1)
        self.assertEqual(self.review("a"), 0)
        self.assertEqual(self.review("b"), 1)
        self.assertEqual(self.review("c"), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
