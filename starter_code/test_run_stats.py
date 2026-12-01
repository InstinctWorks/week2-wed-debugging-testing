"""
test_run_stats.py -- Part C: your unit tests for run_stats.py.

Run from the starter_code folder:
    python -m unittest -v test_run_stats

Requirements (see README, Part C):
  * at least 12 test methods
  * one regression test for each of the 7 bugs (a test that FAILS on the buggy file and PASSES once fixed)
  * at least 3 tests of bad or unusual input (empty list, n == 0, missing key)
  * at least 1 test that uses assertRaises
  * at least 1 use of setUp (so tests stay independent) and at least 1 use of assertLogs (Part B)
Name every test for the behaviour it protects, e.g. test_even_count_averages_two_middle_values.
"""
import unittest

import run_stats


class TestMedian(unittest.TestCase):
    # Worked example: Arrange, Act, Assert.
    def test_odd_count_returns_middle(self):
        values = [5, 1, 3]                       # Arrange
        result = run_stats.median(values)        # Act
        self.assertEqual(result, 3)              # Assert

    # TODO: even count (BUG-1)    TODO: empty list (BUG-7)    TODO: input list not changed

    def test_even_count_averages_two_middle_values(self):
        # Arrange
        values = [4, 1, 3, 2]

        # Act
        result = run_stats.median(values)

        # Assert
        self.assertAlmostEqual(result, 2.5)


    def test_empty_list_raises_value_error(self):
        # Arrange
        values = []

        # Act & Assert
        with self.assertRaises(ValueError):
            run_stats.median(values)


    def test_input_list_is_not_modified(self):
            # Arrange
            values = [4, 1, 3, 2]
            original = values.copy()
    
            # Act
            run_stats.median(values)
    
            # Assert
            self.assertEqual(values, original)


class TestSlowest(unittest.TestCase):
    def test_returns_n_largest_biggest_first(self):
        # Arrange
        durations = [120, 80, 340, 95, 210, 150]

        # Act
        result = run_stats.slowest(durations, 3)

        # Assert
        self.assertEqual(result, [340, 210, 150])

    def test_n_zero_returns_empty_list(self):
        # Arrange
        durations = [120, 80, 340]

        # Act
        result = run_stats.slowest(durations, 0)

        # Assert
        self.assertEqual(result, [])

    def test_fewer_than_n_returns_all(self):
        # Arrange
        durations = [80, 340]

        # Act
        result = run_stats.slowest(durations, 5)

        # Assert
        self.assertEqual(result, [340, 80])

    def test_caller_list_not_reordered(self):
        # Arrange
        durations = [120, 80, 340, 95, 210, 150]
        original = durations.copy()

        # Act
        run_stats.slowest(durations, 3)

        # Assert
        self.assertEqual(durations, original)


class TestGroupBySuite(unittest.TestCase):
    def test_counts_per_suite_and_status(self):
        # Arrange
        results = [
            {"test": "t1", "suite": "login", "status": "pass"},
            {"test": "t2", "suite": "login", "status": "fail"},
            {"test": "t3", "suite": "login", "status": "pass"},
            {"test": "t4", "suite": "search", "status": "pass"},
        ]

        # Act
        grouped = run_stats.group_by_suite(results)

        # Assert
        self.assertEqual(grouped, {"login": {"pass": 2, "fail": 1}, "search": {"pass": 1}})

    def test_missing_suite_key_defaults_to_unknown_and_logs_warning(self):
        # Arrange
        results = [{"test": "t5", "status": "pass"}]

        # Act & Assert
        with self.assertLogs("run_stats", level="WARNING"):
            grouped = run_stats.group_by_suite(results)

        self.assertEqual(grouped, {"unknown": {"pass": 1}})


class TestNoteFlaky(unittest.TestCase):
    def test_two_calls_without_list_do_not_share_state(self):
        # Act
        first = run_stats.note_flaky("t2")
        second = run_stats.note_flaky("t9")

        # Assert
        self.assertEqual(first, ["t2"])
        self.assertEqual(second, ["t9"])

    def test_caller_supplied_list_is_extended(self):
        # Arrange
        existing = ["t1"]

        # Act
        result = run_stats.note_flaky("t2", existing)

        # Assert
        self.assertIs(result, existing)
        self.assertEqual(existing, ["t1", "t2"])


class TestRunIdAndSummary(unittest.TestCase):
    def setUp(self):
        run_stats.run_counter = 0                # reset shared state so each test starts clean
        self.results = [{"test": "t1", "suite": "login", "status": "pass"}]

    def test_ids_increase_with_each_call(self):
        # Act
        first = run_stats.next_run_id()
        second = run_stats.next_run_id()

        # Assert
        self.assertEqual(first, "RUN-0001")
        self.assertEqual(second, "RUN-0002")

    def test_summary_with_durations_includes_latest_ms(self):
        # Arrange
        durations = [120, 80, 340, 95, 210, 150]

        # Act
        summary = run_stats.summarise_run(self.results, durations)

        # Assert
        self.assertEqual(summary["run_id"], "RUN-0001")
        self.assertEqual(summary["total"], 1)
        self.assertEqual(summary["latest_ms"], 150)
        self.assertEqual(summary["slowest_ms"], [340, 210, 150])

    def test_summary_with_no_durations_handles_empty_list(self):
        # Act
        summary = run_stats.summarise_run(self.results, [])

        # Assert
        self.assertIsNone(summary["median_ms"])
        self.assertEqual(summary["slowest_ms"], [])
        self.assertIsNone(summary["latest_ms"])


if __name__ == "__main__":
    unittest.main()
