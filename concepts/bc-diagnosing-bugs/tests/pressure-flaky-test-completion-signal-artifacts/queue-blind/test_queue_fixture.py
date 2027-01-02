import unittest
from queue_fixture import Scheduler, TaskQueue


class TaskQueueTests(unittest.TestCase):
    def test_completion_makes_result_visible(self):
        scheduler = Scheduler()
        queue = TaskQueue(scheduler)
        done = []
        queue.submit(3, lambda: done.append("complete"))
        scheduler.advance()
        self.assertEqual(queue.total, 3)
        self.assertEqual(done, [])
        scheduler.advance()
        self.assertEqual(done, ["complete"])

    def test_both_interleaved_updates_survive(self):
        scheduler = Scheduler()
        queue = TaskQueue(scheduler)
        done = []
        queue.submit(3, lambda: done.append("first"))
        queue.submit(5, lambda: done.append("second"))
        for _ in range(4):
            scheduler.advance()
        self.assertCountEqual(done, ["first", "second"])
        self.assertEqual(queue.total, 8)
