"""Keyword -> complete template program.

In the exam you do not paste the question, you type what it is about: "heap",
"avl", "graph", "hashing", "linked list". This module turns that into one
finished C++ file - class, every operation, and a main() that prints proof
that each operation works - with no scenario in it, so you can paste your own
question's data into main() and rename the class.

The files live in programs/ and are compile-tested by tools/template_test.py.
Nothing here is generated text: the code is the same code every time.
"""

import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRAM_DIR = os.path.join(BASE_DIR, "programs")

# ---------------------------------------------------------------------------
# The topic table.
#   file     : the program in programs/
#   title    : how it is printed to the student
#   primary  : typing one of these words alone selects the topic outright
#   keywords : phrases that point at the topic (multi word phrases score more)
#   adapt    : the one line of advice shown with the file
# ---------------------------------------------------------------------------

TOPICS = [
    {
        "file": "01_array_operations.cpp",
        "title": "array operations (insert, delete, search, traverse)",
        "primary": ["array", "arrays", "array operations", "arraylist"],
        "keywords": ["insert", "delete", "traverse", "traversal", "index", "shift",
                     "2d array", "one dimensional array", "linear array"],
        "adapt": "replace the insert/delete calls in main() with your question's data",
    },
    {
        "file": "02_stack_array.cpp",
        "title": "stack using an array (push, pop, peek)",
        "primary": ["stack", "stacks", "stack array", "array stack"],
        "keywords": ["lifo", "push", "pop", "peek", "top", "overflow", "underflow",
                     "balanced brackets", "parentheses", "stack using array"],
        "adapt": "keep the class, change the pushed values in main()",
    },
    {
        "file": "03_stack_linked.cpp",
        "title": "stack using a linked list",
        "primary": ["linked stack", "stack linked list", "stack using linked list"],
        "keywords": ["dynamic stack", "stack nodes", "stack pointer"],
        "adapt": "same class, only the storage differs from the array version",
    },
    {
        "file": "04_queue_array.cpp",
        "title": "circular queue using an array",
        "primary": ["queue", "queues", "circular queue", "queue array"],
        "keywords": ["fifo", "enqueue", "dequeue", "front", "rear", "ring buffer",
                     "queue using array"],
        "adapt": "change the enqueue values and CAPACITY for your question",
    },
    {
        "file": "05_queue_linked.cpp",
        "title": "queue using a linked list",
        "primary": ["linked queue", "queue linked list", "queue using linked list"],
        "keywords": ["dynamic queue", "queue nodes"],
        "adapt": "same operations as the array queue, no fixed size",
    },
    {
        "file": "06_deque.cpp",
        "title": "double ended queue (both ends)",
        "primary": ["deque", "double ended queue", "double ended"],
        "keywords": ["insertfront", "insertrear", "deletefront", "deleterear",
                     "de queue"],
        "adapt": "both ends are implemented, use whichever end your question asks",
    },
    {
        "file": "07_list_singly.cpp",
        "title": "singly linked list (every operation)",
        "primary": ["linked list", "singly linked list", "list", "linkedlist"],
        "keywords": ["insertat", "deleteat", "node", "next pointer", "traverse list",
                     "reverse list", "count nodes", "single linked list"],
        "adapt": "replace the insert/delete calls in main() with your values",
    },
    {
        "file": "08_list_doubly.cpp",
        "title": "doubly linked list",
        "primary": ["doubly linked list", "double linked list", "doubly"],
        "keywords": ["prev pointer", "backward traversal", "two way list",
                     "two way linked list"],
        "adapt": "forward and backward display are both in main()",
    },
    {
        "file": "09_list_circular.cpp",
        "title": "circular linked list (+ Josephus)",
        "primary": ["circular linked list", "circular list", "ring list"],
        "keywords": ["josephus", "last node to first", "circular", "elimination"],
        "adapt": "eliminateEvery(step) is the Josephus loop if the paper asks it",
    },
    {
        "file": "10_bst.cpp",
        "title": "binary search tree (insert, delete, all traversals)",
        "primary": ["bst", "binary search tree", "binary tree"],
        "keywords": ["inorder", "preorder", "postorder", "level order", "height",
                     "tree traversal", "leaf", "minimum maximum in tree"],
        "adapt": "put your key list in main(); every traversal is already there",
    },
    {
        "file": "11_avl.cpp",
        "title": "AVL tree (all four rotations)",
        "primary": ["avl", "avl tree", "balanced tree", "balanced bst"],
        "keywords": ["rotation", "ll rr lr rl", "balance factor", "height balanced",
                     "self balancing", "self balancing tree"],
        "adapt": "the four rotation cases are shown one after another in main()",
    },
    {
        "file": "12_heap.cpp",
        "title": "heap structure (max heap + min heap, insert, extract, build)",
        "primary": ["heap", "max heap", "min heap", "heaps", "binary heap"],
        "keywords": ["heapify", "sift up", "sift down", "extract max", "extract min",
                     "build heap", "priority", "heap structure"],
        "adapt": "for heap SORT type 'heap sort' - this file is the heap itself",
    },
    {
        "file": "13_priority_queue.cpp",
        "title": "priority queue (heap backed)",
        "primary": ["priority queue", "priority"],
        "keywords": ["triage", "highest priority", "urgent", "priority number"],
        "adapt": "smaller priority number is served first - flip the comparison if asked",
    },
    {
        "file": "14_hash_chaining.cpp",
        "title": "hashing with separate chaining",
        "primary": ["hashing", "hash", "hash table", "hash map", "hashtable"],
        "keywords": ["chaining", "collision", "bucket", "load factor", "hash function",
                     "separate chaining", "dictionary"],
        "adapt": "change TABLE_SIZE and the hash function if the paper fixes them",
    },
    {
        "file": "15_hash_linear_probing.cpp",
        "title": "hashing with linear probing (open addressing)",
        "primary": ["linear probing", "open addressing", "probing"],
        "keywords": ["tombstone", "closed hashing", "probe", "quadratic probing"],
        "adapt": "deletion leaves a tombstone so later probes still work",
    },
    {
        "file": "16_graph_matrix.cpp",
        "title": "graph with adjacency matrix (BFS, DFS, components, cycle)",
        "primary": ["graph", "graphs", "adjacency matrix", "matrix graph"],
        "keywords": ["bfs", "dfs", "breadth first", "depth first", "vertices", "edges",
                     "component", "cycle in graph", "degree"],
        "adapt": "addEdge calls in main() are replaced by your question's edges",
    },
    {
        "file": "17_graph_list.cpp",
        "title": "graph with adjacency list (BFS, DFS, components)",
        "primary": ["adjacency list", "graph list", "linked graph"],
        "keywords": ["sparse graph", "neighbours", "adjacent nodes", "graph nodes"],
        "adapt": "use this one when the paper says adjacency list or linked graph",
    },
    {
        "file": "18_dijkstra.cpp",
        "title": "Dijkstra shortest path",
        "primary": ["dijkstra", "dijkstras algorithm", "shortest path"],
        "keywords": ["distance", "weighted graph", "parent path", "cheapest route",
                     "single source"],
        "adapt": "addEdge(from, to, weight) lines are your weighted graph",
    },
    {
        "file": "19_prim.cpp",
        "title": "Prim minimum spanning tree",
        "primary": ["prim", "prims algorithm", "prims"],
        "keywords": ["mst", "minimum spanning tree", "spanning tree"],
        "adapt": "prints each chosen edge and the total weight",
    },
    {
        "file": "20_kruskal.cpp",
        "title": "Kruskal minimum spanning tree (disjoint set)",
        "primary": ["kruskal", "kruskals algorithm", "kruskals"],
        "keywords": ["disjoint set", "union find", "edge list", "mst"],
        "adapt": "edges are sorted, then union-find skips the cycle edges",
    },
    {
        "file": "21_topological_sort.cpp",
        "title": "topological sort (Kahn and DFS)",
        "primary": ["topological sort", "topological", "topo sort"],
        "keywords": ["kahn", "indegree", "dependency order", "build order",
                     "prerequisite", "dag"],
        "adapt": "addEdge(from, to) means from must come before to",
    },
    {
        "file": "22_sorting.cpp",
        "title": "every sorting algorithm (bubble to heap sort)",
        "primary": ["sorting", "sort", "sorts", "sorting algorithms"],
        "keywords": ["bubble", "selection", "insertion", "merge sort", "quick sort",
                     "heap sort", "heapsort", "mergesort", "quicksort",
                     "counting sort", "ascending order", "descending",
                     "merge", "quick"],
        "adapt": "delete the algorithms the paper does not ask for",
    },
    {
        "file": "23_searching.cpp",
        "title": "linear and binary search (iterative + recursive)",
        "primary": ["searching", "search", "binary search", "linear search"],
        "keywords": ["sequential search", "sorted array", "find element",
                     "first occurrence"],
        "adapt": "binary search needs the sorted array in main()",
    },
    {
        "file": "24_recursion.cpp",
        "title": "recursion set (factorial, fibonacci, gcd, hanoi)",
        "primary": ["recursion", "recursive", "recursive function"],
        "keywords": ["factorial", "fibonacci", "gcd", "power", "sum of digits",
                     "reverse number", "palindrome string", "tower of hanoi", "hanoi"],
        "adapt": "keep the recursive function the question names, drop the others",
    },
    {
        "file": "25_expression.cpp",
        "title": "infix to postfix, evaluation, balanced brackets",
        "primary": ["infix", "postfix", "prefix", "expression conversion",
                     "expression evaluation"],
        "keywords": ["precedence", "evaluate expression", "brackets", "operator",
                     "polish notation", "conversion"],
        "adapt": "put your expression in main(); conversion and evaluation both run",
    },
    {
        "file": "26_matrix_operations.cpp",
        "title": "matrix operations (add, multiply, transpose, identity)",
        "primary": ["matrix", "matrices", "matrix operations", "2d matrix"],
        "keywords": ["addition", "multiplication", "transpose", "identity matrix",
                     "trace", "row column", "two dimensional"],
        "adapt": "fill the two arrays in main() with your matrix values",
    },
    {
        "file": "27_sparse_matrix.cpp",
        "title": "sparse matrix in triplet form (transpose, add)",
        "primary": ["sparse matrix", "sparse", "triplet"],
        "keywords": ["non zero", "triplet form", "row column value", "sparse addition"],
        "adapt": "addTerm(row, column, value) lines are your matrix",
    },
    {
        "file": "28_string_operations.cpp",
        "title": "string operations (reverse, palindrome, vowels, frequency)",
        "primary": ["string", "strings", "string operations", "character array"],
        "keywords": ["reverse string", "palindrome", "palindromes", "vowel", "vowels",
                     "consonant", "consonants", "frequency", "count words",
                     "pattern matching", "substring count"],
        "adapt": "each function is separate - keep the one your question names",
    },
    {
        "file": "29_polynomial.cpp",
        "title": "polynomial as a linked list (add, evaluate)",
        "primary": ["polynomial", "polynomials", "polynomial addition"],
        "keywords": ["coefficient", "exponent", "add polynomials", "power of x"],
        "adapt": "addTerm(coefficient, exponent) lines are your two polynomials",
    },
]

# phrasings that mean a real scenario, not a keyword - those must go to the
# vault or the generator, never to a blank template
SCENARIO_CUE = re.compile(
    r"\btwo\s+stacks\b|\busing\s+two\b|\bqueue\s+using\s+two\s+stacks\b|"
    r"\bfloyd\b|\bloop\s+(in|start|detection)\b|"
    r"\b\d+\s*(nodes|edges|vertices|students|employees|records)\b",
    re.I,
)

MAX_WORDS = 12          # longer than this reads like a sentence, not a keyword
MAX_NUMBERS = 2         # more numbers than this is scenario data

# Words that may sit next to a topic word without turning the input into a
# scenario ("write a program to implement stack" is still just keywords).
FILLER = set("""
a an the of for to with using use used by on in into and or plus
program programs code coding c cpp cplusplus structure structures data ds
implement implementation implementations write wap make create giving give
please simple basic full complete only just exam lab question paper task
without any all each also should must needed need called named
operations operation functions function methods method template
""".split())


def normalise(text):
    """Lower case, punctuation to spaces, one space between words."""
    cleaned = re.sub(r"[^a-z0-9+]+", " ", text.lower())
    return " ".join(cleaned.split())


def _phrase_hit(phrase, sentence):
    return (" " + phrase + " ") in (" " + sentence + " ")


def word_count(text):
    return len(normalise(text).split())


def number_count(text):
    return len(re.findall(r"(?<![a-z0-9])\d+(?![a-z0-9])", text.lower()))


def vocabulary():
    """Every word that belongs to the topic table, plus the filler words."""
    words = set(FILLER)
    for topic in TOPICS:
        for phrase in topic["primary"] + topic["keywords"]:
            for word in normalise(phrase).split():
                words.add(word)
    return words


VOCAB = None


def unknown_words(text):
    """Words in the input that belong to no topic and are not filler."""
    global VOCAB
    if VOCAB is None:
        VOCAB = vocabulary()
    return [word for word in normalise(text).split()
            if word not in VOCAB and not word.isdigit()]


def is_keyword_like(text):
    """True when the pasted text is a topic list, not a full question.

    This is deliberately strict. "heap", "avl", "bfs dfs graph" and
    "write a program that implements stack" are keyword requests. The moment
    one word comes from the scenario ("employee", "marks", "warehouse") the
    text is a question, and a question must be answered by the vault or the
    generator, not by a blank template.
    """
    if not text.strip():
        return False
    if SCENARIO_CUE.search(text):
        return False
    if number_count(text) > MAX_NUMBERS:
        return False
    if word_count(text) > MAX_WORDS:
        return False
    return not unknown_words(text)


def score_topic(topic, sentence, words):
    """How strongly this topic matches, plus which phrases matched."""
    score = 0
    matched = []
    whole = " ".join(words)
    for phrase in topic["primary"]:
        phrase = normalise(phrase)
        if not phrase:
            continue
        if phrase == whole:
            score += 120
            matched.append(phrase)
        elif _phrase_hit(phrase, sentence):
            score += 40
            matched.append(phrase)
    for phrase in topic["keywords"]:
        phrase = normalise(phrase)
        if not phrase:
            continue
        if _phrase_hit(phrase, sentence):
            extra = 10 + 6 * (len(phrase.split()) - 1)
            score += extra
            matched.append(phrase)
    return score, matched


def detect(text):
    """Best template for this text, or None.

    Returns a dict: topic (the table entry), score, matched, alternatives.
    Ties are broken by the number of matched phrases, then by table order, so
    the result is the same on every run.
    """
    if not text.strip():
        return None
    sentence = normalise(text)
    words = sentence.split()
    results = []
    for order, topic in enumerate(TOPICS):
        score, matched = score_topic(topic, sentence, words)
        if score:
            results.append((score, len(matched), -order, topic, matched))
    if not results:
        return None
    results.sort(key=lambda row: (-row[0], -row[1], -row[2]))
    best = results[0]
    alternatives = [row[3] for row in results[1:4] if row[0] >= best[0] * 0.4]
    ties = [row[3] for row in results[1:] if row[0] == best[0]]
    return {
        "topic": best[3],
        "score": best[0],
        "matched": best[4],
        "alternatives": alternatives,
        "ties": ties,
    }


def program(topic):
    """The complete program for a topic."""
    path = os.path.join(PROGRAM_DIR, topic["file"])
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


def catalogue():
    """Every topic as (number, title, the words to type)."""
    rows = []
    for number, topic in enumerate(TOPICS, 1):
        words = ", ".join(topic["primary"][:3])
        rows.append((number, topic["title"], words))
    return rows


def topic_of_file(name):
    """The table entry for a program file name, or None."""
    for topic in TOPICS:
        if topic["file"] == name:
            return topic
    return None


def adapt_note(topic):
    return topic["adapt"]



    for row in catalogue():
        print("%2d  %-58s %s" % row)
    print("")
    for probe in ("heap", "heap sort", "avl", "bst", "hashing", "linear probing",
                  "bfs dfs graph", "linked list", "sorting", "matrix", "stack"):
        found = detect(probe)
        print("%-18s -> %s" % (probe, found["topic"]["file"] if found else "none"))

# ---------------------------------------------------------------------------
# notes that belong to this template, not to some imaginary scenario
# ---------------------------------------------------------------------------

METHOD_LINE = re.compile(r"^\s{2,8}(?:[A-Za-z_][\w:<>,\*& ]*?)\s+([A-Za-z_]\w*)\s*\(")


def _strip_comments(code):
    """Code with // and /* */ comments removed, line numbers preserved."""
    kept = []
    inside_block = False
    for line in code.splitlines():
        if inside_block:
            if "*/" in line:
                inside_block = False
                line = line.split("*/", 1)[1]
            else:
                kept.append("")
                continue
        if "/*" in line:
            before, after = line.split("/*", 1)
            if "*/" in after:
                line = before + after.split("*/", 1)[1]
            else:
                inside_block = True
                line = before
        if "//" in line:
            line = line.split("//", 1)[0]
        kept.append(line.rstrip())
    return "\n".join(kept)


def _methods(code):
    """(name, line number) for every function the file defines, main last out."""
    found = []
    seen = set()
    for number, line in enumerate(code.splitlines(), 1):
        if not line.endswith("{"):
            continue
        match = METHOD_LINE.match(line)
        if not match:
            continue
        name = match.group(1)
        if name in ("if", "for", "while", "switch", "return", "main") or name in seen:
            continue
        seen.add(name)
        found.append((name, number))
    return found


def _main_range(code):
    lines = code.splitlines()
    start = None
    for number, line in enumerate(lines, 1):
        if line.startswith("int main("):
            start = number
            break
    if start is None:
        return None, None
    return start, len(lines)


def _class_names(code):
    names = []
    for name in re.findall(r"\b(?:class|struct)\s+([A-Za-z_]\w*)", _strip_comments(code)):
        if name not in names:
            names.append(name)
    return names


def notes(topic, code, answer_name, question, alternatives=None):
    """A note file written for THIS template: lines, names, what to touch."""
    clean = _strip_comments(code)
    methods = _methods(clean)
    main_start, main_end = _main_range(clean)
    classes = _class_names(code)
    lines = []
    add = lines.append

    add("=" * 70)
    add("TEMPLATE NOTES - %s" % topic["title"])
    add("=" * 70)
    add("You typed   : %s" % question.strip())
    add("Answer file : %s  (%d lines)" % (answer_name, len(code.splitlines())))
    add("Source      : programs/%s" % topic["file"])
    add("")
    add("1. HOW TO MAKE IT YOUR QUESTION'S ANSWER (about 10 minutes)")
    add("   %s." % topic["adapt"])
    if main_start:
        add("   Everything the question changes is inside main(), lines %d to %d."
            % (main_start, main_end))
        add("   The class above main() is finished - do not retype it.")
    if classes:
        add("   If the paper names the class differently, rename: %s"
            % ", ".join(classes[:4]))
        for name in classes[:4]:
            where = [str(number) for number, line in enumerate(clean.splitlines(), 1)
                     if re.search(r"\b(?:class|struct)\s+" + name + r"\b", line)]
            add("     %-18s declared at line %s" % (name, ", ".join(where)))
    add("")
    add("2. THE FUNCTIONS ALREADY WRITTEN (name them in the viva)")
    if methods:
        for name, number in methods:
            add("   %-22s line %d" % (name + "()", number))
    else:
        add("   (this file is written with free functions - see the comments)")
    add("")
    add("3. WHAT main() SHOWS RIGHT NOW")
    add("   It calls every operation once, prints the result of each, and ends")
    add("   with the error case (empty or full), so the marker sees the checks")
    add("   working without typing anything.")
    add("")
    add("4. IF THE PAPER WANTS A DIFFERENT PROGRAM")
    if alternatives:
        for other in alternatives[:3]:
            add("   type %-18s -> %s" % (", ".join(other["primary"][:2]), other["title"]))
    add("   Type help in start.bat for the whole keyword list.")
    add("")
    add("5. BEFORE YOU SUBMIT")
    add("   check.bat  %s" % answer_name)
    add("   then compile it once with g++ -std=c++11 -Wall -Wextra.")
    add("")
    return "\n".join(lines)

if __name__ == "__main__":                       # manual poke
    for row in catalogue():
        print("%2d  %-58s %s" % row)
    print("")
    for probe in ("heap", "heap sort", "avl", "bst", "hashing", "linear probing",
                  "bfs dfs graph", "linked list", "sorting", "matrix", "stack"):
        found = detect(probe)
        print("%-18s -> %s" % (probe, found["topic"]["file"] if found else "none"))

# ---------------------------------------------------------------------------
# notes that belong to this template, not to some imaginary scenario
# ---------------------------------------------------------------------------

METHOD_LINE = re.compile(r"^\s{2,8}(?:[A-Za-z_][\w:<>,\*& ]*?)\s+([A-Za-z_]\w*)\s*\(")


def _strip_comments(code):
    """Code with // and /* */ comments removed, line numbers preserved."""
    kept = []
    inside_block = False
    for line in code.splitlines():
        if inside_block:
            if "*/" in line:
                inside_block = False
                line = line.split("*/", 1)[1]
            else:
                kept.append("")
                continue
        if "/*" in line:
            before, after = line.split("/*", 1)
            if "*/" in after:
                line = before + after.split("*/", 1)[1]
            else:
                inside_block = True
                line = before
        if "//" in line:
            line = line.split("//", 1)[0]
        kept.append(line.rstrip())
    return "\n".join(kept)


def _methods(code):
    """(name, line number) for every function the file defines, main last out."""
    found = []
    seen = set()
    for number, line in enumerate(code.splitlines(), 1):
        if not line.endswith("{"):
            continue
        match = METHOD_LINE.match(line)
        if not match:
            continue
        name = match.group(1)
        if name in ("if", "for", "while", "switch", "return", "main") or name in seen:
            continue
        seen.add(name)
        found.append((name, number))
    return found


def _main_range(code):
    lines = code.splitlines()
    start = None
    for number, line in enumerate(lines, 1):
        if line.startswith("int main("):
            start = number
            break
    if start is None:
        return None, None
    return start, len(lines)


def _class_names(code):
    names = []
    for name in re.findall(r"\b(?:class|struct)\s+([A-Za-z_]\w*)", _strip_comments(code)):
        if name not in names:
            names.append(name)
    return names


def notes(topic, code, answer_name, question, alternatives=None):
    """A note file written for THIS template: lines, names, what to touch."""
    clean = _strip_comments(code)
    methods = _methods(clean)
    main_start, main_end = _main_range(clean)
    classes = _class_names(code)
    lines = []
    add = lines.append

    add("=" * 70)
    add("TEMPLATE NOTES - %s" % topic["title"])
    add("=" * 70)
    add("You typed   : %s" % question.strip())
    add("Answer file : %s  (%d lines)" % (answer_name, len(code.splitlines())))
    add("Source      : programs/%s" % topic["file"])
    add("")
    add("1. HOW TO MAKE IT YOUR QUESTION'S ANSWER (about 10 minutes)")
    add("   %s." % topic["adapt"])
    if main_start:
        add("   Everything the question changes is inside main(), lines %d to %d."
            % (main_start, main_end))
        add("   The class above main() is finished - do not retype it.")
    if classes:
        add("   If the paper names the class differently, rename: %s"
            % ", ".join(classes[:4]))
        for name in classes[:4]:
            where = [str(number) for number, line in enumerate(clean.splitlines(), 1)
                     if re.search(r"\b(?:class|struct)\s+" + name + r"\b", line)]
            add("     %-18s declared at line %s" % (name, ", ".join(where)))
    add("")
    add("2. THE FUNCTIONS ALREADY WRITTEN (name them in the viva)")
    if methods:
        for name, number in methods:
            add("   %-22s line %d" % (name + "()", number))
    else:
        add("   (this file is written with free functions - see the comments)")
    add("")
    add("3. WHAT main() SHOWS RIGHT NOW")
    add("   It calls every operation once, prints the result of each, and ends")
    add("   with the error case (empty or full), so the marker sees the checks")
    add("   working without typing anything.")
    add("")
    add("4. IF THE PAPER WANTS A DIFFERENT PROGRAM")
    if alternatives:
        for other in alternatives[:3]:
            add("   type %-18s -> %s" % (", ".join(other["primary"][:2]), other["title"]))
    add("   Type help in start.bat for the whole keyword list.")
    add("")
    add("5. BEFORE YOU SUBMIT")
    add("   check.bat  %s" % answer_name)
    add("   then compile it once with g++ -std=c++11 -Wall -Wextra.")
    add("")
    return "\n".join(lines)
