# Week 2 Wednesday — Python Debugging & Testing

A Python debugging and testing exercise from Revature's QE training: given a test-run statistics module with seven planted defects, diagnose each one with the debugger, fix it, and build a regression test suite that proves the fixes.

This is coursework, not production software — the module under test (`run_stats.py`) is intentionally small so the focus stays on debugging technique (reproduce, isolate, hypothesize, verify) and unit testing fundamentals (`unittest`, `assertRaises`, `assertLogs`, test independence).

## What's here

- **`starter_code/run_stats.py`** — statistics helpers for a test-run report (`median`, `slowest`, `group_by_suite`, `note_flaky`, `next_run_id`, `summarise_run`). All seven planted bugs are fixed; see [Bugs fixed](#bugs-fixed-original-exercise) below.
- **`starter_code/run_report.py`** — a runner that reproduces each bug ticket on demand and configures logging (console at INFO, file at DEBUG, written to `run_report.log`).
- **`starter_code/test_run_stats.py`** — 15 `unittest` tests covering all seven bugs plus edge cases (empty input, `n == 0`, a missing `suite` key, independent mutable state, and a logged warning).
- **`starter_code/debug_log.md`** — the original debugging log: symptom, hypothesis, debugger evidence, root cause, and fix for each of the seven bugs, written while working through the exercise.

## Bugs fixed (original exercise)

Diagnosed and fixed using `pdb`; see `starter_code/debug_log.md` for the full reproduce/isolate/hypothesize/verify notes on each one.

| Bug | Problem | Fix |
|---|---|---|
| BUG-1 | `median()` of an even-length list returned the wrong middle element | Average the two middle values when the count is even |
| BUG-2 | `slowest()` used `durations[:n-1]`, dropping one requested result | Use `sorted(...)[::-1][:n]` instead |
| BUG-3 | `group_by_suite()` raised `KeyError` on the first result for a new suite | Initialize each suite's dict before incrementing a status count |
| BUG-4 | `note_flaky(test_name, flaky=[])` shared one list across all calls | Default to `None` and create a new list per call when none is given |
| BUG-5 | `next_run_id()` raised `UnboundLocalError` incrementing the module counter | Add `global run_counter` |
| BUG-6 | `slowest()`'s original `.sort()` mutated the caller's list, corrupting `latest_ms` | Fixed by the BUG-2 rewrite, which no longer sorts in place |
| BUG-7 | `summarise_run()` crashed on an empty `durations` list | Return `None` for `median_ms`/`latest_ms` and `[]` for `slowest_ms` when there are no durations |

## Portfolio additions (this pass)

The items below were added after the original exercise to make the repository self-contained and presentable; they are not part of the graded Wednesday exercise itself:

- Completed the remaining `TODO` test stubs in `test_run_stats.py` (originally only the median tests were written) — 11 additional tests across `TestSlowest`, `TestGroupBySuite`, `TestNoteFlaky`, and `TestRunIdAndSummary`.
- This README.
- A GitHub Actions workflow (`.github/workflows/tests.yml`) that runs the test suite on push/PR.

## Running

From the `starter_code` folder:

```bash
# Run every ticket and show OK / WRONG / CRASH for each
python run_report.py

# Run one ticket and let a crash show its full traceback
python run_report.py 3

# Run one ticket under the debugger
python -m pdb run_report.py 3
```

(Windows: use `py` instead of `python` if `python` opens the Microsoft Store.)

No third-party dependencies — standard library only.

## Testing

From the `starter_code` folder:

```bash
python -m unittest -v test_run_stats
```

Expected: `OK` (15 tests).

## Repository structure

```
starter_code/
  run_stats.py        statistics helpers (all 7 bugs fixed)
  run_report.py       ticket runner + logging configuration
  test_run_stats.py   unittest suite (15 tests)
  debug_log.md        original debugging log (reproduce/isolate/hypothesize/verify per bug)
.github/workflows/tests.yml
```

## Known limitations

- Standard-library only exercise; no packaging, CLI argument validation beyond what `run_report.py` needs, or persistence beyond the log file.
- `run_report.py`'s per-ticket `run_stats.run_counter = 0` resets mean tickets 6 and 7 both report `RUN-0001` when run together — that's intentional for the demo (each ticket is self-contained), not a bug.

## Project status

Complete: all seven planted bugs fixed and verified, full regression test suite, logging configured.

## Technologies

Python (standard library only: `unittest`, `logging`, `pdb`).
