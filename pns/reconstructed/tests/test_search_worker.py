import unittest

from pns_minigamer.ui.search_worker import run_search_task


class FakeWorker:
    def __init__(self, interrupted=False):
        self.interrupted = interrupted

    def isInterruptionRequested(self):
        return self.interrupted


class SearchWorkerLifecycleTests(unittest.TestCase):
    def test_result_is_forwarded_when_worker_is_active(self):
        results = []
        errors = []
        run_search_task(FakeWorker(), lambda: 42, results.append, errors.append)
        self.assertEqual(results, [42])
        self.assertEqual(errors, [])

    def test_exception_is_forwarded_when_worker_is_active(self):
        results = []
        errors = []

        def fail():
            raise ValueError("invalid puzzle")

        run_search_task(FakeWorker(), fail, results.append, errors.append)
        self.assertEqual(results, [])
        self.assertEqual(len(errors), 1)
        self.assertIsInstance(errors[0], ValueError)
        self.assertEqual(str(errors[0]), "invalid puzzle")

    def test_requested_cancellation_suppresses_result(self):
        results = []
        errors = []
        run_search_task(FakeWorker(interrupted=True), lambda: 42, results.append, errors.append)
        self.assertEqual(results, [])
        self.assertEqual(errors, [])

    def test_requested_cancellation_suppresses_exception(self):
        results = []
        errors = []

        def fail():
            raise RuntimeError("late failure")

        run_search_task(FakeWorker(interrupted=True), fail, results.append, errors.append)
        self.assertEqual(results, [])
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
