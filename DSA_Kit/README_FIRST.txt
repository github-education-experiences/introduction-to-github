==========================================================
  DSA_Kit - START HERE
  Data Structures (C++) + Assembly Language (8086)
==========================================================

WHAT IS IN THIS FOLDER
  Two jobs, both offline, no AI, no model, no download:

  1. ANSWER      ask.bat
     Paste an exam question, type END, and get the complete C++
     (or 8086 assembly) answer, written to output\.

     TYPE KEYWORDS INSTEAD OF THE QUESTION - the fastest way now.
       heap            full MaxHeap + MinHeap class, every operation,
                       build-heap, extract, and a main() that proves it
       avl             AVL tree with all four rotations
       graph bfs dfs   adjacency matrix graph, BFS, DFS, components
       hashing         hash table with chaining
       linked list     singly linked list, every operation
     "heap" gives the heap structure itself; "heap sort" gives the
     sorting file. Type "help" to see all 29 programs.

     EVERY KEYWORD WRITES TWO FILES, nothing else:
       template_heap.cpp   the structure alone - class, every operation,
                           main() that proves each one. No scenario, no
                           placeholder. ~70% of your answer is done; you
                           paste your question's data into main().
       scenario_heap.cpp   a worked example of the same structure (an
                           office scenario from the library, or one written
                           for this folder when the library has none).
     No notes file is written for keywords - two programs are the answer.
     * "stack / queue / linked list / BST ..." questions are built
       from YOUR words: your class name, your capacity, your
       operations. A requirement list is checked before you see it.
     * Graph / scenario questions (cities, routes, hops, costs) are
       solved for real: the numbers printed by the program are the
       numbers computed from your own edge table.
     * Everything else (AVL, heap, hashing, graphs, 8086 code) comes
       from the library - 126 verified C++ programs and 20 assembly
       programs, each one complete and compile-tested, or from the
       29 keyword templates in programs\ when you type only keywords.

  2. NOTES       written next to every answer, ABOUT YOUR question
     output\notes_<answer>.txt  - open it in Notepad:
       what to change in THAT file for YOUR paper - the class
       name, the capacity, the data type, the sample values, the
       operations your question names that the file does not have
       (with the method to paste, taken from the same structure),
       the line numbers of the checks, and the 20 second answer.
     Nothing in it is a generic essay: every line is a difference
     between what you typed and what the file contains.

  3. CHECK       grade.bat
     Paste the code YOU wrote in the lab. It compiles it, runs
     GCC's static analyzer, runs the program, checks every rule a
     marker ticks, and ends with an estimate out of 10 and the
     list of what is still missing.

WHAT YOU NEED
  Nothing. Python 3.13 is inside the folder (runtime\python\), so
  a PC with no Python, no internet and no rights to install anything
  still runs every bat file. g++ is only used by grade.bat for the
  compile and analyzer lines; if it is missing, the logic checks
  still run and the report says which lines were skipped.
  Code::Blocks and Dev-C++ already ship g++ and are found
  automatically, even when PATH was never set up.


STEP 0 - NEW PC? RUN SETUP FIRST
  Double click  setup.bat
  It checks the runtime, the four modules, the library, write access
  and the compiler, and ends with:
      SETUP OK - this PC can run ask.bat, grade.bat and verify.bat.
  If it says NOT READY, the zip was not extracted as a whole folder.

STEP 1 - TEST IT ONCE
  Double click  verify.bat        must end with  Result: READY
  Then, with the wifi off, run one stack question and one linked
  list question. Each must print "Requirement check: N / N" and
  write an exam_notes file.

STEP 2 - EXAM DAY
  Double click  ask.bat
  Paste the whole question (scenario, class name, capacity,
  operations - everything the paper says).
  Type  END  on its own line, press Enter.
  Open  answers\  ->  the .cpp file is what you submit, and
  output\notes_<same name>.txt says what to edit first.
  Every question gets its OWN file, named from your question
  (queue_hospital_patients.cpp), so asking a second question
  never overwrites the first answer. answers\_LAST.txt points
  at the newest pair.
  Whole thing takes about 5 seconds.

STEP 3 - BEFORE THE LAB CHECK
  Double click  grade.bat, paste the code you are about to submit,
  type END. Fix what it lists until the estimate is 9 or 10.
  Report saved as answers\check_report.txt.


WHICH FILE IS WHICH
  ask.bat       the solver + notes          <- use this
  grade.bat       grades code you wrote       <- use this too
  setup.bat       will this PC run it?
  verify.bat   am I ready?
  runtime\python\ bundled Python 3.13 (do not delete)
  answer.py        question -> answer
  spec_builder.py      builds single-structure programs from the question
  notes_writer.py        writes the notes (rules, no model)
  grade.py        compiler + marker checklist
  library\          the verified answers
  library\INDEX.md  question type -> file map
  answers\        your answers, notes and reports land here


IF SETUP ITSELF LOOKS WRONG
  "Could not find platform independent libraries <prefix>"
      -> runtime\python\python313.zip is missing. That file IS the
         Python standard library, and Windows dropped it when the zip
         was opened instead of extracted. Right click DSA_Kit.zip ->
         Extract All -> C:\ , then run setup.bat from C:\DSA_Kit.
         ask.bat now tests this before running and says the same.

  "cc1plus.exe - System Error ... libmpc-3.dll was not found"
  "probe.exe - System Error ... libstdc++-6.dll was not found"
      -> the g++ on this PC is a half installed MinGW (Code::Blocks
         20.03 without its DLLs). It is NOT this folder: the answers
         and notes do not need a compiler at all.
         setup.bat now compiles a test file with every g++ it finds,
         so it tells you "compiler works" or "compiler broken" with
         the reason instead of pretending.
         Fix (once, then setup.bat again):
           1. reinstall Code::Blocks WITH the compiler, or
           2. install MSYS2:  pacman -S mingw-w64-ucrt-x86_64-gcc
         grade.bat still gives the logic marks without a compiler;
         only the compile and analyzer lines are skipped.

         Two extra protections are built in now:
           * every program the folder builds is linked with -static, so
             the EXE carries libstdc++/libgcc inside it and starts even
             when C:\MinGW\bin is not on PATH;
           * Windows is told not to open those red "System Error"
             boxes for test programs - the result is reported as text.

IF SOMETHING LOOKS WRONG
  "Question type : code / theory" on a graph question
      -> the edge table was not recognised. Keep it in one of these
         shapes:   0 -> 1 (32)    /    0 1 32    /    1 0 A 1 B 32
  "No route found"
      -> the edge table you pasted is incomplete or points the wrong
         way. Paste the full table from the paper.
  No exam_notes file
      -> answers\ is read-only. Move the whole folder to C:\DSA_Kit.
  Nothing happens on double click, or "runtime is missing"
      -> the folder was copied without runtime\. Unzip DSA_Kit.zip
         again, the whole folder. Python is inside it.
==========================================================
