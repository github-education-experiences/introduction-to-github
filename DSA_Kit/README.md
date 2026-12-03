# DSA_Kit

C++ data structures and 8086 assembly, offline. Python 3.13 is bundled in
`runtime/python/`.

```
setup.bat    once per PC        -> SETUP OK / NOT READY + reason
verify.bat   folder complete?   -> Result: READY
ask.bat      keyword or question -> output\*.cpp
grade.bat    code you wrote     -> score out of 10
```

| input | what answers it | output |
|---|---|---|
| a keyword (`heap`, `avl`, `graph bfs dfs`, `hashing`) | `catalog.py` + `templates/` | `template_<kw>.cpp` + `scenario_<kw>.cpp` |
| a whole question | `spec_builder.py`, else `library/` | `<words>.cpp` + `notes_<words>.txt` |
| C++ you wrote | `grade.py` | score out of 10 and what is missing |

```
answer.py          keyword or question -> files
catalog.py         keyword -> template
spec_builder.py    program built from the question's own words
notes_diff.py      notes for a pasted question
notes_writer.py    notes for a built program
grade.py           compiles, runs, scores
toolchain.py       finds a g++ that works
templates/         31 keyword templates
templates/examples/ 7 worked examples
library/cpp/       126 C++ programs, KEYWORDS: on line 1
library/asm/       20 assembly programs
library/INDEX.md   topic -> file
runtime/python/    bundled Python 3.13
output/            everything written
```

Tests: `tools/template_test.py` (402), `graph_test.py` (7 graph questions,
compiled and run), `output_test.py` (14), `stress_test.py` (1280 questions),
`package_test.py` (234 files), `launcher_test.py` (84).
