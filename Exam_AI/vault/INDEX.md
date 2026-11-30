# Vault index - question to file map

Every file in `vault/` starts with a `KEYWORDS:` line, so `start.bat` ranks these
files automatically. This page is the human map: find the question type, open the
file listed, and you get the complete program with its expected console output.

## C++ data structures (`vault/dsa_cpp/`)

| Question wording likely in the paper | File |
|---|---|
| singly linked list: insert head/tail/position, delete, reverse, detect cycle, merge two sorted lists | `01_singly_linked_list.cpp` |
| doubly linked list, circular linked list, traverse forward and backward | `02_doubly_circular_list.cpp` |
| stack using array, stack using linked list, balanced brackets, infix to postfix, postfix evaluation | `03_stack_queue_expressions.cpp` |
| binary search tree insert/search/delete, AVL rotations LL RR LR RL, tree traversals | `04_bst_avl_tree.cpp` |
| min heap, max heap, heapify, heap sort, priority queue by heap | `05_min_max_heap.cpp` |
| graph using static array of edges, DFS path with hops and distance, detect cycle (3 colour) | `06_graph_static_array_dfs_cycle.cpp` |
| weighted graph, Dijkstra shortest path, Prim minimum spanning tree, adjacency list | `07_graph_weighted_dijkstra_prim.cpp` |
| merge sort, quick sort, binary search iterative and recursive | `08_sorting_searching.cpp` |
| hash table with linear probing, insert/search/delete, collision count | `09_hash_table_linear_probing.cpp` |
| matrix addition, multiplication, transpose, trace, identity check | `10_matrix_operations.cpp` |
| factorial, Fibonacci, Tower of Hanoi, GCD, power, digit sum (recursion) | `11_recursion_basics.cpp` |
| string length, reverse, palindrome, vowels, case change, word count | `12_string_operations.cpp` |
| array insert/delete at position, second largest, rotate, remove duplicates, reverse in place | `13_array_operations.cpp` |
| sparse matrix representation, triplet form, transpose, addition | `14_sparse_matrix.cpp` |
| polynomial as array: add, multiply, evaluate, degree | `15_polynomial_array.cpp` |
| linked list: insert sorted, delete duplicates, rotate, pairwise swap, split, detect loop start | `16_linked_list_advanced.cpp` |
| polynomial using linked list: insert term, add, multiply, display | `17_polynomial_linked_list.cpp` |
| Josephus problem, circular list elimination, counting-out game | `18_josephus_circular_list.cpp` |
| stack applications: balanced brackets, infix to postfix, postfix evaluation, reverse string, decimal to binary | `19_stack_applications.cpp` |
| deque, double ended queue, queue using two stacks, priority queue, ticket counter simulation | `20_queue_applications.cpp` |
| binary tree traversals, height, leaves, mirror, node count, expression tree evaluation, build from preorder+inorder | `21_binary_tree_operations.cpp` |
| adjacency matrix, BFS, DFS, degree, in-degree, connected components, directed graph | `22_graph_adjacency_matrix.cpp` |
| topological sort, Kahn algorithm, dependency order, course scheduling | `23_topological_sort.cpp` |
| Kruskal minimum spanning tree, union find, disjoint set, path compression | `24_kruskal_mst.cpp` |
| Bellman-Ford, negative weights, negative cycle detection, relaxation | `25_bellman_ford_shortest_path.cpp` |
| Floyd-Warshall, all pairs shortest path, transitive closure, graph diameter | `26_floyd_warshall_all_pairs.cpp` |
| separate chaining hash table, load factor, longest chain, dictionary | `27_hash_table_chaining.cpp` |
| linear search, binary search, interpolation search, count occurrences, first occurrence | `28_searching_algorithms.cpp` |
| bubble sort, selection sort, insertion sort, shell sort, comparisons and swaps | `29_sorting_elementary.cpp` |
| merge sort, quick sort, heap sort, counting sort, radix sort | `30_sorting_advanced.cpp` |
| naive pattern matching, KMP, failure table, anagram check, character frequency | `31_string_algorithms.cpp` |
| Fibonacci DP, longest common subsequence, 0/1 knapsack, edit distance, coin change | `32_dynamic_programming.cpp` |
| reverse linked list, Floyd cycle, middle node, remove duplicates, nth from end, merge sorted lists | `33_linked_list_interview.cpp` |
| open addressing: linear, quadratic, double hashing, rehashing, probe counts | `34_hash_collision_strategies.cpp` |
| level order traversal, level by level print, spiral/zigzag, leaves, full tree check | `35_tree_level_order.cpp` |
| adjacency matrix, M^2/M^3, walks of length k, triangle count trace(A^3)/6, in/out degree, transpose | `36_graph_matrix_powers.cpp` |
| BFS with queue contents after every dequeue, dist/parent arrays, BFS tree, non-tree edge level differences | `37_bfs_queue_trace.cpp` |
| DFS discovery/finish times d/f, tree/back/forward/cross edges, low values, articulation points | `38_dfs_times_lowlink.cpp` |
| 6x6 maze, BFS distance of every cell, number of shortest routes, DFS route and visited count | `39_maze_bfs_dfs.cpp` |
| Prim with key[]/parent[] printed each step, decrease-key count, second-best spanning tree | `40_prim_key_parent_mst.cpp` |
| long long linked list system, duplicate ids, stable reorder by type, second largest distinct | `41_linked_bank_long_long.cpp` |

## 8086 assembly (`vault/coal_asm/`)

| Question wording likely in the paper | File |
|---|---|
| read a multi digit number, print a number, boilerplate `.model small` | `01_multidigit_io_boilerplate.asm` |
| array of numbers: sum, min, max, average, bubble sort ascending/descending | `02_array_stats_bubble_sort.asm` |
| string input, reverse a string, palindrome test | `03_strings_reverse_palindrome.asm` |
| procedures, stack frame (`push bp` / `mov bp, sp`), recursive factorial and Fibonacci | `04_procedures_stack_recursion.asm` |
| convert string to upper case and lower case | `05_string_case_conversion.asm` |
| sum and average of an array of words | `06_sum_average_array.asm` |
| factorial using recursion | `07_factorial_recursive.asm` |
| `.model small` full program with `.stack`, `.data`, `.code` | `08_model_small_hello.asm` |
| selection sort an array of bytes | `09_selection_sort_array.asm` |
| count vowels and consonants in a string | `10_count_vowels.asm` |
| linear search in an array, print index or not found | `11_linear_search.asm` |
| Fibonacci series first ten terms | `12_fibonacci_series.asm` |
| prime number check | `13_prime_check.asm` |
| string length without library | `14_string_length.asm` |
| first five Fibonacci numbers stored in consecutive memory | `15_fibonacci_memory_store.asm` |
| bubble sort of roll-number digits with before/after dump | `16_bubble_sort_digits.asm` |
| number pyramid cumulative sum (s = 11 gives 506) | `17_pyramid_cumulative_sum.asm` |
| missing number in 1..N with duplicates, built-in duplicate removal | `18_missing_number_duplicates.asm` |
| INT 10h service 13h, coloured text, video mode, INT 16h wait | `19_int10h_colour_text.asm` |
| IVT hook, INT 1Ch handler, IRET, restore the old vector | `20_ivt_hook_restore.asm` |

## How the numbering works

`01` to `41` (C++) and `01` to `20` (assembly) are topic order, not difficulty.
When two files cover the same topic, the later one is the extended version - for
example `02_array_stats_bubble_sort.asm` also sorts, and `30_sorting_advanced.cpp`
adds radix, counting and heap sort on top of `29_sorting_elementary.cpp`.
