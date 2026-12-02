# Stress test report - 30 Nov 2026

Package tested: `Exam_AI.zip` (7.00 MB, 191 files, md5 `1c7313c69d5a516395ed7c234fec3327`)
Commit: `411abd2` on branch `arena/f95ca5dc-introduction-to-github`
Drive link: https://drive.google.com/file/d/1Ydc1sfxNBHAqFE_1rdHnZRQFqbXfnQtm/view?usp=drivesdk

## 1. Question routing and answer quality

`tools/stress_test.py` builds 1,280 questions and runs every one through the real
solver, then compiles and grades the answer it produced.

| Measure | Result |
|---|---|
| Questions | 1,280 (1,260 C++ vault scenarios + 14 generated-answer + 6 assembly) |
| Right topic first | 1,280 / 1,280 - 100.0 % |
| Answer scores >= 8/10 | 1,280 / 1,280 - 100.0 % |
| Answer scores 10/10 | 1,280 / 1,280 - 100.0 % |
| Same exact file first | 1,009 / 1,280 - 78.8 % (the rest are another scenario of the same template) |

`tools/rubric_eval.py` (graded per rubric item) gives 634 cases, mean 10.00,
min 10.00, 100 % at 7/10 or better.

## 2. Vault

* 126 C++ programs, 34 topics, all 10.0/10 under `check.py`.
* All 126 compile with `g++ -std=c++17 -Wall -Wextra` with zero warnings.
* 20 assembly programs, each with its expected output documented.

## 3. Clean-folder audit (fresh unzip, as a new PC would see it)

* `setup.py` -> `SETUP OK`, `selfcheck.py` -> `Result: READY`.
* No absolute paths (`/home/...`, `C:\Users\...`) anywhere in shipped files.
* All four `.bat` launchers are pure CRLF, no stray LF.
* Bundled `runtime/python/python.exe` present; solver runs with no system Python.
* Ten sample questions routed correctly (heap sort, Dijkstra, linear probing,
  AVL, adjacency-list BFS, queue from two stacks, 8086 recursion, plain stack,
  plain queue, comparison question).
* `answers\` is cleaned at the start of each run, so it only ever holds the
  current answer and its notes.

## 4. Fixed during this pass

1. Family routing rewritten so the container word beats the storage word
   ("undo stack built with linked nodes" was matched to a linked list).
2. `priority ... queue` / `triage` wording now reaches the priority-queue files.
3. "Balanced" only means AVL when the question also talks about trees.
4. Bracket / infix / postfix questions go to the stack files again.
5. Loop-detection questions no longer hit the graph cycle files.
6. Assembly questions can no longer be answered with generated C++.
7. Generated stack/queue/list/BST answers now carry two teaching comments and
   score 10.0 instead of 8.5-9.6.
8. Full rebuild now deletes stale vault files (two files had shared a number).
9. Heap sort added (4 programs) because "heap sort the array" was landing on a
   heap class instead of a sort.
10. Comparison and theory questions go to the notes instead of being answered
    with a made-up program.

## 5. Known limits

* Theory / "difference between" questions return the relevant program plus the
  notes; there is no written essay answer.
* A question that does not name the structure at all ("arrange these numbers")
  is matched by keyword; naming the structure always wins.
* `check.py` stops at 8.75 when a program has no `const int` size and fewer
  than two comments - that is deliberate, those are the real marking rules.
* The assembly paper itself (the second paper) is not built yet; the 20
  assembly answers that exist are already wired into the solver.
