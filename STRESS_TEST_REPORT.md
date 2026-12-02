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

## 6. Answer folder and question-specific notes (second pass)

The old solver wrote every generated answer to the same name
(`answer_1_stack_array.cpp`), deleted the folder at the start of each run, and
on the vault path printed the program without ever saving a file. That is what
made the folder look "fucked up": answers overwrote each other, and sometimes
no file appeared at all.

What it does now:

* every answer is saved as a real file named from the question
  (`queue_array_hospital_patient_queue_patientqueue.cpp`), so a second question
  never touches the first answer, and nothing is deleted at start-up;
* the vault path saves the chosen program too, with the right extension
  (`.cpp` / `.asm`);
* asking the same question twice reuses its file instead of making a copy;
* `answers\_LAST.txt` always points at the newest answer and its notes.

The notes are no longer a per-family essay. `diffnotes.py` compares the pasted
question with the produced file and prints only differences, with line numbers
and the exact text to replace:

    CLASS NAME   your question: EmployeeTree / this file: EmployeeIndex
                 change line 23 ... also lines 183, 188, 249 ...
    CAPACITY     your question: 50 / this file: TABLE_SIZE = 11 (line 8)
    DATA TYPE    int -> string, with the lines that use it
    NAME         display -> this file calls it print() (241), wrapper given
    MISSING OPS  deleteAt - paste this method (from a verified file, same
                 structure and same type), or one-line wrapper when a synonym
                 already exists
    SAMPLES      the file inserts 104, 215 ... your paper says 7, 3, 9

Assembly answers get an assembly note (messages, data, procedures with line
numbers) and comparison questions get a written comparison table instead of a
program pretending to answer them.

`tools/answers_test.py` runs 12 questions plus three folder rules and checks
every one of them: one file per question, correct extension, notes present, no
generic text, every cited line number inside the file, every quoted line equal
to the real line, no overwrite between different questions, and a friendly
message on empty input. Result: **14 / 14 checks pass**, with the 1,280-question
routing test still at 100 % / 100 % at 10/10 afterwards.

## 7. Packaging failure found on the user's PC (fixed)

The zip that was handed over could not run at all. The message on screen was
`Could not find platform independent libraries <prefix>`, and `setup.bat`
printed it too.

Cause: `tools/make_zip.py` skipped every `*.zip` file while packing, and
`runtime/python/python313.zip` **is** the Python standard library. The runtime
shipped with its interpreter but without `os`, `re`, `json`, `sqlite3` and
everything else, so it could not start a single script. The Linux-side tests
never caught it because they ran on the system Python, not the bundled one.

Fixes in this build:

* `make_zip.py` keeps `python313.zip` (and no longer skips `.zip` at all) -
  the package is 10.56 MB now, 33 runtime files instead of 32;
* `setup.py` checks `python313.zip` by name and fails loudly if it is missing;
* all four `.bat` launchers now run `python.exe -c "import os, sys"` before
  using the bundled runtime, fall back to a system Python if that fails, and
  otherwise print the real cause and the fix instead of a Python traceback;
* `tools/package_test.py` refuses to call a build good unless the zip has the
  runtime, the stdlib (with the four modules we import), the 8 program files,
  CRLF launchers, the runtime guard in each launcher, >= 100 C++ and >= 15
  assembly answers, and every module imported by the shipped code present in
  the stdlib zip.

Second problem on that PC: `cc1plus.exe - System Error ... libmpc-3.dll was not
found`. That is a half-installed MinGW on the machine, not the folder - the
answers and notes never need a compiler. `compiler.py` now probes every g++
it can find by compiling and running a real file, puts the compiler's DLL
folders on PATH first (which repairs the common "DLL exists but is not on
PATH" case), caches the winner, and otherwise prints:

    A compiler was found but it cannot run:
       C:\Program Files\CodeBlocks\MinGW\bin\g++.exe
          -> cc1plus cannot load its DLLs (libmpc-3.dll missing from PATH)
    Fix: reinstall Code::Blocks with the compiler, or install MSYS2 ...

`setup.bat` reports "compiler works (tested)" or that block, and `check.bat`
still gives every logic mark when no compiler works.

## 8. Compiler that compiles but cannot run (build 3)

The setup on PC 2 reached every Python check and then stopped at the compiler:

```
[WARN] compiler for check.bat not usable on this PC
       C:\MinGW\bin\g++.exe -> compiled but printed ''
```

and Windows put up two modal boxes (`probe.exe - System Error`,
`libstdc++-6.dll` / `libgcc_s_dw2-1.dll` not found). Diagnosis: that MinGW
compiles and links fine, but the EXE it produces needs MinGW's own runtime
DLLs at run time, and `C:\MinGW\bin` was not on PATH when the probe ran the
program. Empty stdout with a dead process is a *start* failure, not a wrong
answer.

Four changes, all in `compiler.py` / `check.py` / `setup.py`:

1. `link_variants()` tries `-static`, then `-static-libgcc -static-libstdc++`,
   then a plain link. Whichever variant compiles *and runs* is remembered in
   `runtime/compiler.txt` and used for every program the folder builds, so
   the student's EXE carries libstdc++/libgcc inside it.
2. The probe and `check.run_code` run the binary with
   `compiler_finder.environment()` — the compiler's own directory is on PATH,
   so a DLL that is only findable next to g++.exe is still found.
3. On Windows, `SetErrorMode(SEM_FAILCRITICALERRORS | SEM_NOOPENFILEERRORBOX)`
   stops the modal "System Error" dialogs. A missing DLL is now reported as
   `compiled but the program cannot start (needs libstdc++-6.dll)` and exit
   code `0xC0000135` is decoded instead of silently read as "printed ''".
4. `supports_analyzer()` probes `-fanalyzer` instead of assuming it (GCC only),
   and candidate paths containing a doubled backslash are filtered out.

`setup.py` now ends in one of two honest verdicts: compiler tested and working,
or `SETUP OK - answers, notes and selfcheck work on this PC` plus the note that
`check.bat` will skip the compile/analyzer lines and still award the logic
marks.

Verified in this sandbox (Linux `g++`, not Windows):

| Check | Result |
|---|---|
| `compiler.find_working(refresh=True)` | `True /usr/bin/g++` — compiled and ran a test program |
| probe with a compiler that rejects `-static` | falls through the variants, still `True` |
| probe with a compiler that always errors | `(False, 'cc1plus.exe: error: broken install')` |
| `check.py vault/dsa_cpp/003_stack_array_plate_warehouse.cpp` | 10.0 / 10 |
| `setup.py` | `SETUP OK - this PC can run start.bat, check.bat and selfcheck.bat` |
| `tools/answers_test.py` | 14 checks, 0 failed |
| `tools/stress_test.py` | 1280 questions, 100 % >=8/10, 100 % 10/10, topic@1 100 % |
| `tools/package_test.py` | 194 files, 10.56 MB, stdlib intact, cpp 126 / asm 20 |

`make_zip.py` now refuses to build a zip whose `runtime/python` lacks
`python.exe`, `python313.dll`, `python313.zip` or `vcruntime140.dll`, after a
build once shipped without the standard library.

Still not proven: whether `-static` fixes the linking on **that** PC. Only
`setup.bat` on the student's machine can answer that; the fallback path keeps
the folder useful if it cannot.

## 9. Keyword mode: type the topic, get the whole program (build 4)

In the lab the student does not paste the question - they type what it is
about: `heap`, `avl`, `graph bfs dfs`, `hashing`. Until now that went through
vault search, which returned a *scenario* answer: typing `heap` gave
`075_heap_sort_marks_sort.cpp` (heap sort for student marks), not a heap.

New path: `templates.py` + `programs/` (29 complete programs).

| What was asked | Before | Now |
|---|---|---|
| `heap` | heap sort, marks scenario | `12_heap.cpp` - MaxHeap and MinHeap classes, insert, extract, peek, build-heap, heap sort, display |
| `heap sort` | same file | `22_sorting.cpp` - every sort, heap sort included |
| `avl` | a scenario AVL answer | `11_avl.cpp` - all four rotations, delete, traversals |
| `graph bfs dfs` | one graph scenario | `16_graph_matrix.cpp` - BFS, DFS, components, cycle check |
| `hashing` | a scenario hash answer | `14_hash_chaining.cpp` |

The 29 programs cover arrays, stack (array/linked), queue (array/linked),
deque, singly/doubly/circular list, BST, AVL, heap, priority queue, hashing
(chaining and linear probing), graph (matrix/list), Dijkstra, Prim, Kruskal,
topological sort, all sorting algorithms, linear/binary search, recursion,
expression conversion, matrix operations, sparse matrix, strings and
polynomials. Each one is a finished program: class, every operation, and a
`main()` that calls each operation and prints the result, then `system("pause")`.
No scenario text, no placeholder, no `TODO`.

Two rules keep it honest:

1. **A template is only handed out for keywords.** `is_keyword_like()` rejects
   the input when any word is not a topic word or filler, when there are more
   than two numbers (scenario data), when it is longer than 12 words, or when it
   matches a scenario cue ("two stacks", "loop in a linked list"). A real
   question still goes to the vault or the generator - a blank template is never
   the answer to a scenario question.
2. **Notes are written about that file, not about a fiction.** `templates.notes()`
   prints the class names with line numbers, every function with its line, the
   exact line range of `main()` that the question will change, and which keyword
   gets the neighbouring program.

Verified in this sandbox (Linux `g++`):

| Check | Result |
|---|---|
| `tools/template_test.py` part 1 - all 29 programs compile `-Wall -Wextra` with no warning and run (exit 0, real output) | 29 / 29 |
| part 2 - 83 keyword phrasings route to the expected program | 83 / 83 |
| part 2b - 5 scenario sentences are kept out of keyword mode | 5 / 5 |
| part 3 - 5 keywords write 5 separate answer files, each byte-identical to its program | pass |
| part 3 - a scenario sentence still takes the normal path | pass |
| `check.py` on `template_heap.cpp` | 10.0 / 10 |
| `selfcheck.py` | `keyword 'heap' -> the heap program` OK, `programs/ 29 programs` OK |
| `tools/answers_test.py` | 14 checks, 0 failed |
| `tools/stress_test.py` (1280 questions) | 100 % >=8/10, 100 % 10/10, topic@1 1268/1280 (99.1 %), right file first 999/1280 (78.0 %) |
| `tools/package_test.py` | 225 files, 10.60 MB, stdlib intact, cpp 126 / asm 20 |

The 12 questions that lost their "right file first" mark are not questions:
they are pure keyword strings such as `bst binary search tree insert search -
write the full program`. A template is the correct answer to those, which is
exactly the behaviour this build was asked for.

## 10. Two files per keyword, no notes file (build 5)

The keyword path used to write one template plus a `notes_*.txt` per request.
The notes were judged clutter, so they are gone from this path: a keyword now
produces **two programs and nothing else**.

```
heap  ->  template_heap.cpp    the structure alone, class + every operation + main()
          scenario_heap.cpp    a worked example of the same structure
```

The second file is chosen from a table in `templates.py` (`SCENARIO`):

* 22 topics take the best vault file whose name carries the structure
  (`_heap_max_`, `_graph_list_`, `_hash_linear_` ...), searched with
  `vault_search` and then filtered, so `heap` gets
  `067_heap_max_priority_dispatch.cpp` and not the heap-sort scenario;
* 7 topics have no vault counterpart (plain array, searching, recursion,
  matrix operations, sparse matrix, strings, polynomial) - these now ship a
  scenario written for the package in `programs/scenarios/`, so every one of
  the 29 keywords still returns two files.

Real questions are unchanged: they still get one scenario answer and the
question-specific notes file, because that is where the diff matters.

### What the review of this change turned up

| Found | Fixed |
|---|---|
| `array` produced `template.cpp` - the stop-word list used for question names ate the word | keyword file names now come from the words typed (`save_named`) |
| typing "linked stack" scored a tie with "stack" and could return the array stack | a longer matching phrase now scores higher than a shorter one |
| "circular linked list" collected the points of both its own phrase and the shorter "list" | only the longest matching primary phrase counts |
| "write a program for heap", "heap in c++", "implement heap using class" were read as questions because `c++` and `class` were unknown words | punctuation dropped, `class/classes/object/oop` added to the filler words |
| the launcher guard imported `specgen, diffnotes, compiler` but not `templates` | all four `.bat` files now test `templates` too, and `package_test.py` fails if they do not |
| `solve.py` imported `coach` and carried a dead FTS `build_index()`, `check.py` imported `shutil`, `specgen.py` two dead flags, `coach.py` a dead local | removed; `pyflakes` on `Exam_AI/*.py` is now silent |
| `_LAST.txt` was not updated on the keyword path | it lists both files |
| zip did not require `programs/scenarios/` | `package_test.py` fails below 7 scenarios |

### Verified in this sandbox (Linux `g++`)

| Check | Result |
|---|---|
| `tools/template_test.py` | **341 / 341** |
| - templates + scenarios compile `-Wall -Wextra` with no warning and run | 36 / 36 |
| - 83 hand-written keyword phrasings route correctly | 83 / 83 |
| - 174 generated phrasings (`X`, `write a program for X`, `X in c++`, `implement X using class`, `simple X program`, `X - write the full program`) for all 29 topics | 174 / 174 |
| - all 29 topics write exactly two correct files, no notes, no stray file | 29 / 29 |
| - the files solve.py wrote compile and run | 12 / 12 |
| - scenario sentences stay out of keyword mode | 6 / 6 |
| `tools/answers_test.py` | 14 / 14 |
| `tools/stress_test.py` | 1280 questions, 100 % >=8/10, 100 % 10/10, topic@1 1264/1280 (98.8 %), right file first 995/1280 (77.7 %) |
| `tools/package_test.py` | 232 files, 10.61 MB, 29 templates + 7 scenarios, stdlib intact |
| fresh unzip: 5 keywords, 10 files, all compiled clean | pass |
| `pyflakes Exam_AI/*.py` | no findings |

The 16 questions that no longer return their vault file are keyword strings
("bst binary search tree insert search - write the full program") or
"topic + lab task" lines; a template is the correct answer to those.

### Still not proven

The Windows side - `-static` linking and the launcher guards - is only
verified on Linux here. `setup.bat` on the student's PC is the proof.
