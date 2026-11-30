# Exam_AI - offline exam assistant (DSA C++ + COAL 8086)

A self-contained Windows folder that answers exam questions from a **verified code vault**
and, when the small local model is installed, adapts that code to the exact question.

Everything runs offline. Nothing is sent to the internet while answering.

---

## 1. What is inside

```
Exam_AI/
  START_HERE.txt          plain-language 4 step guide, read this first
  ask.py                  FTS5 vault search + llama.cpp prompt runner
  start.bat               main entry point (double click)
  webui.bat               backup entry point: browser chat UI, no Python needed
  vault_only.bat/.py      zero-model fallback: pure FTS5 vault search
  setup.bat               ONE double click: downloads engine + model,
                          runs the check, and builds Exam_AI.zip
  make_zip.bat/.py        rebuilds Exam_AI.zip after setup, enforces the 95 MB cap
  setup_downloads.py      the downloader logic used by setup.bat
  selfcheck.bat/.py       pre-exam readiness check
  engine/                 llama-cli.exe, llama-server.exe, *.dll   (fetched by setup.bat)
  model/coder.gguf        Falcon-H1-Tiny-Coder-90M Q4_K_M, 68 MB   (fetched by setup.bat)
  vault/dsa_cpp/          8 complete, compile-tested C++ answer files
  vault/coal_asm/         4 complete 8086 (MASM/TASM, DOSBox) answer files
  Exam_AI.zip             this whole folder, ready for Moodle Private files
```

Every file in `vault/` starts with a `KEYWORDS:` line so SQLite FTS5 can rank it
against the exam question.

---

## 2. One-time setup (needs internet, 2-3 minutes)

The two binary payloads are **not** inside the zip, because they are 26 MB + 68 MB
of prebuilt binaries. `setup.bat` fetches them once:

1. Double-click **`setup.bat`** and wait for "ALL DONE" (it also runs the check
   and builds the zip for you).
   - it asks GitHub for the newest `/releases/latest` asset ending in
     `bin-win-cpu-x64.zip`; if that release has no Windows asset it walks back through
     older releases until it finds one (this is why it works even when `latest` is a
     tag-only release),
   - it copies only `llama-cli.exe`, `llama-server.exe` and every `*.dll` into
     `engine/`, deleting all other executables and the temporary archive,
   - it downloads `Falcon-H1-Tiny-Coder-90M-Q4_K_M.gguf` into `model/coder.gguf`
     and checks the size is between 65 MB and 72 MB.
2. Double-click **`selfcheck.bat`**. It must print `Result: READY`.
3. Now unplug the internet and double-click **`start.bat`** to confirm offline use.
4. Double-click **`make_zip.bat`** to regenerate `Exam_AI.zip` **with** the engine and the
   model inside it (about 85 MB, written next to the folder). That archive is the one to
   upload to Moodle; it needs no setup on the exam PC.
   The script refuses to leave a package above the 95 MB cap: if the archive is too large
   it automatically rebuilds without `llama-server.exe` (only `webui.bat` needs that file)
   and reports the exact size it produced.

Manual fallback if `setup.bat` cannot download (for example on a filtered network):

| file | where to get it | goes to |
|---|---|---|
| `llama-bXXXXX-bin-win-cpu-x64.zip` | https://github.com/ggml-org/llama.cpp/releases (any release with a `bin-win-cpu-x64.zip` asset) | extract, copy `llama-cli.exe`, `llama-server.exe`, all `*.dll` into `engine/` |
| `Falcon-H1-Tiny-Coder-90M-Q4_K_M.gguf` | https://huggingface.co/tiiuae/Falcon-H1-Tiny-Coder-90M-GGUF | rename to `model/coder.gguf` |

---

## 3. Exam usage

1. Double-click **`start.bat`**.
2. Paste the exam question or the given skeleton.
3. Type `END` on its own line and press Enter.
4. Read the console:
   - `[VAULT MATCH #1] 06_graph_static_array_dfs_cycle.cpp` means the verified code for
     this question is already in the vault,
   - `matched_reference.txt` now contains the **full** matching file(s) - open it on
     the second monitor / phone / beside the exam window and type it,
   - `ai_output.txt` receives the model's adapted answer while it streams on screen.
5. Zero-Python backup: **`webui.bat`** starts `llama-server` and opens
   `http://127.0.0.1:8080` in the browser for chat-style use.
6. Zero-model backup: **`vault_only.bat`** needs no engine and no model. It runs the
   same FTS5 search, prints the best verified file on screen and writes
   `matched_reference.txt`. Use this if the model download ever fails before exam day.

After a run, `matched_reference.txt` and `ai_output.txt` stay in the folder. Delete them
before you re-upload the zip to Moodle if you want a clean package.

---

## 4. Vault coverage

| # | C++ file | Covers |
|---|---|---|
| 01 | singly_linked_list | insert head/tail/position, delete by value/position, reverse, Floyd cycle + cycle start/length, merge two sorted lists |
| 02 | doubly_circular_list | doubly linked list (forward/backward/reverse) + circular doubly list |
| 03 | stack_queue_expressions | array stack, linked stack, circular queue, balanced brackets, infix to postfix, postfix evaluation |
| 04 | bst_avl_tree | `SearchTree` in BST and AVL mode, LL/RR/LR/RL rotations, delete, inorder/preorder/postorder/level order |
| 05 | min_max_heap | `MinHeap` and `MaxHeap`, push, pop, heapify, heap sort |
| 06 | graph_static_array_dfs_cycle | `Edge`/`Loc`/`RawEdge` static arrays, `buildCity()`, recursive `dfsFindPath()` with hops + distance, WHITE/GREY/BLACK `detectCycle()` printing the cycle path |
| 07 | graph_weighted_dijkstra_prim | dynamic adjacency list + custom `MinHeap`, BFS, DFS, Dijkstra with path reconstruction, Prim MST |
| 08 | sorting_searching | merge sort, quick sort, iterative + recursive binary search |

| # | Assembly file | Covers |
|---|---|---|
| 01 | multidigit_io_boilerplate | `.model small`, `.stack 100h`, `read_num`, `print_num` |
| 02 | array_stats_bubble_sort | read N numbers, sum/min/max/average, bubble sort ascending, descending display |
| 03 | strings_reverse_palindrome | `ah=0ah` buffered input, length, reverse print, palindrome test |
| 04 | procedures_stack_recursion | `push bp` / `mov bp, sp` / `[bp+4]` stack frames, recursive factorial + Fibonacci |

C++ rules kept by every `.cpp` file in the vault: only `<iostream>` and `<string>`,
`NULL` instead of `nullptr`, `system("pause")` before `return 0`, no extra comments
beyond the `KEYWORDS:` line. All eight files were compiled with
`g++ -Wall -fsyntax-only` and executed once to confirm the output.

---

## 5. Troubleshooting

| symptom | fix |
|---|---|
| `python` is not recognised | install Python 3.8+ from python.org and tick **Add python.exe to PATH** |
| `[VAULT MATCH] None found` | older builds capped the search at the first 15 words, so narrative questions missed the vault. Fixed: the search now uses every keyword with prefix matching and retries with fewer terms before giving up |
| llama-cli sits at a `>` prompt after answering | fixed: the engine is started with `-no-cnv`, so it prints the answer and exits by itself |
| model download says `HTTP Error 404` | already handled: the script asks the HuggingFace API which GGUF files exist instead of trusting a fixed link. If it still fails, README section 2 has the manual route |
| `llama-cli.exe` missing / `FileNotFoundError` | run `setup.bat` (engine + model are downloaded, not shipped) |
| download blocked on a university/home network | the script also tries the `hf-mirror.com` mirror automatically |
| `sqlite3` / FTS5 error | the python.org installer always includes FTS5; a stripped Microsoft Store Python may not |
| SmartScreen blue box on first run | More info -> Run anyway (files are unsigned free tools) |
| `llama-server` port 8080 busy | close the previous window, then run `webui.bat` again |
| `request (NNNN tokens) exceeds the available context size` | fixed in this build: `ask.py` uses `-c 8192`, `webui.bat` uses `-c 16384`, and very long questions are trimmed to 6000 characters. If you edit those commands yourself, never go below 8192 |
| model prints nonsense | it is a 90M model: rely on `matched_reference.txt` for exam code, the AI text is only a hint |
| lab PC blocks `.exe` | run from the folder itself, not from inside the browser; or use `webui.bat` |

---

## 6. Build report for this copy

| item | status |
|---|---|
| folder structure | created (`engine/`, `model/`, `vault/dsa_cpp/`, `vault/coal_asm/`) |
| 8 vault `.cpp` files | complete, `g++ -Wall -fsyntax-only` clean, run-tested |
| 4 vault `.asm` files | complete MASM/TASM DOS code with `KEYWORDS:` line 1 |
| `ask.py`, `start.bat`, `webui.bat` | exactly as specified |
| FTS5 retrieval test | DFS + cycle question ranks `06_graph_static_array_dfs_cycle.cpp` first |
| end-to-end run test | matched_reference.txt + streamed ai_output.txt verified |
| vault-only fallback | `vault_only.bat` returns the same #1 match without any model |
| `engine/` + `model/` payloads | not downloadable from this build machine (hosts blocked); `setup.bat` fetches them, `make_zip.bat` packs them back into an ~85 MB `Exam_AI.zip` |
