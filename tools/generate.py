#!/usr/bin/env python3
"""Generates one standalone C++20 project per solution version of every LeetCode problem, plus the indexes.

Every problem is defined in its own file, tools/problems/pNNNN.py, as a dict PROBLEM. Its versions are ordered from the
simplest to the most efficient. Run from anywhere:

    python3 tools/generate.py            # everything
    python3 tools/generate.py 1 15 200   # only these problems (and the indexes)
"""
import html
import importlib.util
import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import run_guide  # noqa: E402
ROOT = TOOLS.parent
STANDARD = 20
MAX_VERSIONS = 5

HELPERS = {f.stem: f.read_text() for f in (TOOLS / "helpers").glob("*.hpp")}
HASH_TEST = (TOOLS / "helpers" / "my_hash_map_test.cpp").read_text()
CSS = (TOOLS / "engine" / "animator.css").read_text()
JS = (TOOLS / "engine" / "animator.js").read_text()

# Solutions must use our own hash map / hash set, never the ones of the standard library.
FORBIDDEN = re.compile(r"\bunordered_\w+")

# Which name needs which standard header. The #include lines of every file are derived from the names it uses.
STD_HEADERS = {
    'algorithm': r"std::(max|min|sort|stable_sort|reverse|fill|swap_ranges|find|copy_n|copy|count|count_if|none_of|for_each|minmax|is_sorted|sort_heap|equal_range|set_intersection|find_if_not|includes|max_element|any_of|all_of|find_if|lower_bound|upper_bound|binary_search|next_permutation|max_element|min_element|shuffle|unique|nth_element|equal|partial_sort|rotate|clamp|remove|remove_if|transform|sample|mismatch|partition|make_heap|push_heap|pop_heap|replace)\b",
    'array': r"std::array\b",
    'bit': r"std::(popcount|countr_zero|countl_zero|bit_floor|bit_width|has_single_bit|bit_ceil)\b",
    'bitset': r"std::bitset",
    'cctype': r"std::(isdigit|isalpha|isalnum|isupper|islower|tolower|toupper|isspace)\b",
    'climits': r"\b(INT|LLONG|UINT|CHAR)_(MAX|MIN)\b",
    'cmath': r"std::(sqrt|pow|floor|ceil|log|log2|log10|sin|cos|tan|atan|atan2|acos|asin|hypot|cbrt|llround|lround|round|isinf|isnan|fabs|fmod|exp)\b",
    'cstddef': r"std::(size_t|ptrdiff_t)",
    'cstdint': r"std::u?int(8|16|32|64|ptr)_t",
    'cstdlib': r"std::(abs|div|strtoll|labs)\b",
    'deque': r"std::deque",
    'functional': r"std::(greater|less|function|hash|plus|equal_to)\b",
    'iterator': r"std::(ssize|back_inserter|next|prev|distance|make_move_iterator|advance)\b",
    'limits': r"std::numeric_limits",
    'list': r"std::list\b",
    'map': r"std::(map|multimap)\b",
    'memory': r"std::(unique_ptr|shared_ptr|make_unique|make_shared)\b",
    'mutex': r"std::mutex",
    'numbers': r"std::numbers",
    'numeric': r"std::(accumulate|gcd|lcm|iota|partial_sum|inner_product|midpoint)\b",
    'optional': r"std::(optional|nullopt)\b",
    'queue': r"std::(queue|priority_queue)\b",
    'random': r"std::(mt19937|uniform_|bernoulli_|random_device)",
    'regex': r"std::regex",
    'set': r"std::(set|multiset)\b",
    'sstream': r"std::\w*stringstream",
    'stack': r"std::stack\b",
    'stdexcept': r"std::(invalid_argument|out_of_range|logic_error|runtime_error)\b",
    'string': r"std::(string|to_string|stoi|stoll|getline)\b",
    'string_view': r"std::string_view",
    'tuple': r"std::(tuple|tie|get)\b",
    'utility': r"std::(move|swap|pair|exchange|forward|make_pair)\b",
    'vector': r"std::vector\b",
}

# The same for our own headers, which are copied into the src/ folder of every project that uses them.
OWN_HEADERS = {
    "list_node": r"\bListNode\b",
    "tree_node": r"\bTreeNode\b",
    "my_hash_map": r"\bMyHashMap\b|\bhashOf\(",
    "my_hash_set": r"\bMyHashSet\b",
    "string_utils": r"(?<![\w.:>])(split|join|repeat|replaceAll|trim|toLowerCase|toUpperCase)\(",
    "container_utils": r"\btake(Top|Front|Back)\(",
}

GITIGNORE = "build/\n.idea/\n.vscode/\ncompile_commands.json\n.DS_Store\n__pycache__/\n"

MAKEFILE = """# make           builds and runs the tests
# make sanitize  the same with the address and undefined behaviour sanitizers
# make clean     removes build/
CXX ?= c++
CXXFLAGS ?= -O2
override CXXFLAGS += -std=c++20 -Wall -Wextra -Wno-char-subscripts
BUILD ?= build

HEADERS := $(wildcard src/*.hpp tests/*.hpp)
TESTS := $(patsubst tests/%.cpp,$(BUILD)/%,$(sort $(wildcard tests/*_test.cpp)))

.PHONY: test sanitize clean

test: $(TESTS)
\t@for t in $(TESTS); do echo "$$(basename $$t):"; ./$$t || exit 1; done

$(BUILD)/%: tests/%.cpp $(HEADERS)
\t@mkdir -p $(BUILD)
\t$(CXX) $(CXXFLAGS) $< -o $@

sanitize:
\t@$(MAKE) test BUILD=build/sanitize CXXFLAGS="-O1 -g -fsanitize=address,undefined -fno-sanitize-recover=undefined"

clean:
\trm -rf build
"""

CMAKE = """cmake_minimum_required(VERSION 3.20)
project(__NAME__ LANGUAGES CXX)

if(NOT CMAKE_BUILD_TYPE AND NOT CMAKE_CONFIGURATION_TYPES)
    set(CMAKE_BUILD_TYPE Release)
endif()
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
if(NOT MSVC)
    add_compile_options(-Wall -Wextra -Wno-char-subscripts)
endif()

enable_testing()
file(GLOB test_sources CONFIGURE_DEPENDS tests/*_test.cpp)
foreach(source IN LISTS test_sources)
    get_filename_component(name ${source} NAME_WE)
    add_executable(${name} ${source})
    add_test(NAME ${name} COMMAND ${name})
endforeach()
"""


# Best order for learning: each stage builds on the earlier ones. (name, why it comes here, topics it covers)
STAGES = [
    ("Arrays and strings", "Loops, indexing and in-place edits: the base for everything else.", ["Array", "Array / String", "String", "Strings", "Simulation"]),
    ("Hashing", "Trade memory for speed: look things up instead of searching.", ["Arrays & Hashing", "Hashmap", "Hash Map", "Counting"]),
    ("Sorting", "Put data in order first and many problems become a single pass.", ["Sorting"]),
    ("Two pointers", "Walk an ordered array from two places at once.", ["Two Pointers"]),
    ("Sliding window", "Two pointers that keep a running summary of what lies between them.", ["Sliding Window"]),
    ("Prefix sums", "Answer range questions by subtracting two running totals.", ["Prefix Sum", "Kadane's Algorithm"]),
    ("Binary search", "Halve the search space, including searching directly for the answer.", ["Binary Search"]),
    ("Stacks and queues", "Remember unfinished work; monotonic stacks find the next greater element.", ["Stack", "Monotonic Stack", "Queue"]),
    ("Linked lists", "Careful pointer changes, slow and fast pointers.", ["Linked List"]),
    ("Matrices", "Two-dimensional indexing and traversal patterns.", ["Matrix"]),
    ("Math", "Digits, divisors and number patterns.", ["Math", "Number Theory"]),
    ("Bit manipulation", "Work on the binary form of numbers.", ["Bit Manipulation"]),
    ("Recursion and divide and conquer", "Solve a problem with smaller copies of itself; needed for trees.", ["Recursion", "Divide & Conquer", "Divide and Conquer"]),
    ("Binary trees", "Recursion on a structure: depth-first and breadth-first.", ["Binary Tree General", "Binary Tree DFS", "Binary Tree BFS", "Tree"]),
    ("Binary search trees", "Trees that keep their values in order.", ["Binary Search Tree"]),
    ("Heaps", "Always have the smallest or largest item at hand.", ["Heap"]),
    ("Tries", "Trees of characters for prefix lookups.", ["Trie"]),
    ("Intervals", "Sort by an end point, then sweep.", ["Intervals"]),
    ("Greedy", "Make the locally best choice, and know why it is safe.", ["Greedy"]),
    ("Backtracking", "Explore every choice and undo it.", ["Backtracking", "Enumeration"]),
    ("Graphs", "Trees with cycles: traversal, components, topological order.", ["Graph General", "Graph", "Graph DFS", "Graph BFS", "Union Find"]),
    ("Shortest paths", "Weighted graphs: Dijkstra, Bellman-Ford, Floyd-Warshall, spanning trees.", ["Shortest Path"]),
    ("Dynamic programming in one dimension", "Backtracking with memory: store answers to subproblems.", ["1D DP", "Dynamic Programming"]),
    ("Dynamic programming in several dimensions", "Grids, pairs of strings, intervals, subsets and trees as states.", ["Multidimensional DP"]),
    ("String algorithms", "Matching with KMP, Z and rolling hashes.", ["String Matching"]),
    ("Randomized algorithms", "Use chance on purpose: sampling and shuffling.", ["Randomized"]),
    ("Design", "Combine the structures above into one class.", ["Design"]),
    ("Advanced range structures", "Fenwick and segment trees, sweeps over ordered sets.", ["Fenwick Tree", "Segment Tree"]),
]
STAGE_OF = {t: i for i, (_, _, ts) in enumerate(STAGES) for t in ts}
COMPANIES = {int(k): v for k, v in json.loads((TOOLS / "companies.json").read_text()).items()}


def learning_order(probs):
    """Stage by stage, easy to hard, and the most frequently asked problems first within a difficulty."""
    level = {"Easy": 0, "Medium": 1, "Hard": 2}
    return sorted(probs, key=lambda p: (STAGE_OF[p["topic"]], level[p["diff"]], -COMPANIES.get(p["num"], 0), p["num"]))


def code_only(text):
    """The text without comments."""
    return re.sub(r"//[^\n]*|/\*.*?\*/", "", text, flags=re.S)


def own_headers(text):
    code = code_only(text)
    used = [h for h, names in OWN_HEADERS.items() if re.search(names, code)]
    if "string_utils" in used:
        # a class may define a function with one of these names itself
        names = set(re.findall(OWN_HEADERS["string_utils"], code))
        if all(re.search(rf"(?:std::\w[\w:<>]*|void|int|bool)&? {n}\(", code) for n in names):
            used.remove("string_utils")
    return sorted(used)


def includes(text):
    code = code_only(text)
    return "".join(f"#include <{h}>\n" for h, names in sorted(STD_HEADERS.items()) if re.search(names, code))


def file_name(cls):
    """TwoSum -> two_sum, UniqueBSTsII -> unique_bs_ts_ii."""
    return re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", cls)).lower()


def solution_file(v):
    std, own = includes(v["code"]), "".join(f'#include "{h}.hpp"\n' for h in own_headers(v["code"]))
    return "\n".join(part for part in ("#pragma once\n", std, own, v["code"].strip("\n") + "\n") if part)


def test_file(v):
    std = includes(v["test"])
    own = "".join(f'#include "../src/{h}.hpp"\n' for h in own_headers(v["test"])) + '#include "check.hpp"\n'
    return "\n".join(part for part in (f'#include "../src/{v["file"]}.hpp"\n', std, own, v["test"].strip("\n") + "\n") if part)


def helpers_for(v):
    hs = set(own_headers(v["code"])) | set(own_headers(v["test"]))
    if hs & {"my_hash_map", "my_hash_set"}:
        hs |= {"my_hash_map", "my_hash_set"}
    return sorted(hs)


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    p = mod.PROBLEM
    assert f"p{p['num']:04d}" == path.stem, f"{path}: wrong file name"
    assert 1 <= len(p["versions"]) <= MAX_VERSIONS, f"{p['num']}: at most {MAX_VERSIONS} versions"
    for i, v in enumerate(p["versions"], 1):
        v["v"] = f"v{i}"
        v["dir"] = f"v{i}-" + re.sub(r"[^a-z0-9]+", "-", v["name"].lower()).strip("-")
        v.setdefault("test", p["test"])
        v["cls"] = re.findall(r"^(?:class|struct) (\w+)", v["code"], re.M)[-1]  # the solution is the last class of the file
        v["file"] = file_name(v["cls"])
        bad = FORBIDDEN.search(v["code"])
        assert not bad, f"{p['num']} {v['v']}: uses std::{bad.group(0)}; use MyHashMap / MyHashSet instead"
        v["cx"] = complexity(v)
        assert "?" not in (v["cx"]["time"], v["cx"]["space"]), f"{p['num']} {v['v']}: time and space are required"
    return p


def dir_name(p):
    return f"{p['num']:04d}-{p['slug']}"


def write(path, text):
    """Writes only what changed, so that unchanged projects need no new build."""
    data = text if isinstance(text, bytes) else (text.strip("\n") + "\n").encode("utf-8")
    if path.exists() and path.read_bytes() == data:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def inline_md(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    return t


def md_to_html(text):
    """Small Markdown subset: headings, fenced code, bullet/numbered lists, bold, inline code, paragraphs."""
    out, para, lst, code = [], [], None, None
    def flush():
        nonlocal para, lst
        if para:
            out.append("<p>" + inline_md(" ".join(para)) + "</p>")
            para = []
        if lst:
            tag = lst[0]
            out.append(f"<{tag}>" + "".join(f"<li>{inline_md(i)}</li>" for i in lst[1]) + f"</{tag}>")
            lst = None
    for line in text.strip().splitlines():
        if code is not None:
            if line.strip().startswith("```"):
                out.append("<pre><code>" + html.escape("\n".join(code)) + "</code></pre>")
                code = None
            else:
                code.append(line)
            continue
        s = line.strip()
        if s.startswith("```"):
            flush(); code = []
        elif not s:
            flush()
        elif s.startswith("#"):
            flush(); lvl = len(s) - len(s.lstrip("#")); out.append(f"<h{lvl + 1}>{inline_md(s[lvl:].strip())}</h{lvl + 1}>")
        elif re.match(r"^[*-] ", s):
            if para: out.append("<p>" + inline_md(" ".join(para)) + "</p>"); para = []
            if not lst or lst[0] != "ul": flush(); lst = ("ul", [])
            lst[1].append(s[2:])
        elif re.match(r"^\d+\. ", s):
            if para: out.append("<p>" + inline_md(" ".join(para)) + "</p>"); para = []
            if not lst or lst[0] != "ol": flush(); lst = ("ol", [])
            lst[1].append(re.sub(r"^\d+\. ", "", s))
        elif lst and line.startswith("  "):
            lst[1][-1] += " " + s
        else:
            if lst: flush()
            para.append(s)
    flush()
    return "\n".join(out)


def is_cubic(expr):
    """Products of three sizes, such as n³, k·n² or m·n·k, without a logarithm or an exponential."""
    e = expr.lower().replace(" ", "")
    if re.search(r"log|!|[0-9a-z]\^[a-z(]|⁴|\^4|[+]", e): return "³" in e and not re.search(r"!|[0-9a-z]\^[a-z(]", e)
    return bool(re.search(r"³|\^3|[a-z]·[a-z]²|²·[a-z]|[a-z]·[a-z]·[a-z]", e))


def cx_class(expr):
    e = expr.lower().replace(" ", "")
    inner = e[2:-1] if e.startswith("o(") else e
    if "2^" in e or "!" in e or "4^" in e or "3^" in e or "k^" in e: return "exp"
    if "²" in e or "^2" in e or re.search(r"[a-z]·[a-z]", inner) and "log" not in inner or "n*m" in inner or "m*n" in inner: return "n2"
    if "log" in inner:
        return "log" if re.fullmatch(r"log\w*\(?\w*\)?", inner) or re.fullmatch(r"log\(?[a-z·+]+\)?", inner) else "nlogn"
    if inner in ("1",): return "1"
    return "n"


def complexity(v):
    def grab(kind):
        m = re.search(kind + r":\s*\*\*(.+?)\*\*\s*(?:[—–-]+\s*(.*))?", v["approach"])
        return (m.group(1).strip(), (m.group(2) or "").strip()) if m else ("?", "")
    t, tw = grab("Time")
    s, sw = grab("Space")
    return {"time": t, "timeWhy": tw, "space": s, "spaceWhy": sw,
            "tc": "n3" if is_cubic(t) else v.get("tc") or cx_class(t), "sc": "n3" if is_cubic(s) else v.get("sc") or cx_class(s)}


def variant_nav(vs, cur):
    if len(vs) == 1:
        return ""
    links = "".join(
        f'<a class="{"on" if v["v"] == cur["v"] else ""}" href="../../{v["dir"]}/animation/index.html">{v["v"]} · {html.escape(v["name"])}</a>'
        for v in vs)
    return f'<nav class="variants" aria-label="Solution variants">{links}</nav>'


def compare_table(vs, cur):
    if len(vs) == 1:
        return ""
    rows = "".join(
        f'<tr class="{"on" if v["v"] == cur["v"] else ""}"><td><a href="../../{v["dir"]}/animation/index.html">{v["v"]}</a></td>'
        f'<td>{html.escape(v["name"])}</td><td><code>{html.escape(v["cx"]["time"])}</code></td><td><code>{html.escape(v["cx"]["space"])}</code></td></tr>'
        for v in vs)
    return f'<div class="card md" style="margin-top:18px"><h3>All variants of this problem</h3><table class="cmp"><tr><th>Version</th><th>Approach</th><th>Time</th><th>Space</th></tr>{rows}</table></div>'


def animation_html(p, vs, v, solution_src):
    cx = v["cx"]
    meta = {"num": p["num"], "title": p["title"], "idea": v["idea"], **cx}
    title = html.escape(p["title"])
    vlabel = f'<span class="vtag">{v["v"]} · {html.escape(v["name"])}</span>'
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p['num']}. {title} ({v['v']}) · Animated walkthrough</title>
<style>
{CSS}</style>
</head>
<body>
<header>
  <div class="hwrap">
    <span class="hnum">#{p['num']}</span><h1>{title}</h1><span class="badge {p['diff']}">{p['diff']}</span><span class="topic">{html.escape(p['topic'])}</span>{vlabel}
    <span class="spacer"></span>
    <a class="lc" href="https://leetcode.com/problems/{p['slug']}/" target="_blank" rel="noopener">LeetCode ↗</a>
    <div class="themes" role="group" aria-label="Theme"><button data-theme="light">☀ Light</button><button data-theme="medium">◐ Medium</button><button data-theme="dark">☾ Dark</button></div>
  </div>
  <nav class="tabs">
    <button data-tab="problem" class="on"><span class="n">1</span>Problem</button>
    <button data-tab="walk"><span class="n">2</span>Walkthrough</button>
    <button data-tab="cx"><span class="n">3</span>Complexity</button>
    <span class="spacer"></span>{variant_nav(vs, v)}
  </nav>
</header>
<main>
  <section class="tab on" id="tab-problem">
    <div class="two">
      <div class="card md">{md_to_html(p['spec'])}</div>
      <div>
        <div class="card md">
          <h3>💡 Key idea ({v['v']} · {html.escape(v['name'])})</h3>
          <div class="idea">{html.escape(v['idea'])}</div>
          {md_to_html(v['approach'])}
          <div class="chips"><span class="chip">⏱ {html.escape(cx['time'])}</span><span class="chip">🧠 {html.escape(cx['space'])}</span><span class="chip">🎬 <span id="scount"></span>&nbsp;scenarios</span></div>
          <button class="cta" data-goto="walk">▶ Start the animated walkthrough</button>
        </div>
      </div>
    </div>
  </section>

  <section class="tab" id="tab-walk">
    <div class="scen" id="scen"></div>
    <section id="stage" aria-live="polite"></section>
    <div class="narr" id="narr"><span class="spk">🔊</span><span id="say"></span></div>
    <div id="controls">
      <button id="first" title="First step">⏮</button>
      <button id="prev" title="Previous step (←)">◀</button>
      <button id="play" class="primary" title="Play / pause (space)">▶ Play</button>
      <button id="next" title="Next step (→)">▶</button>
      <button id="last" title="Last step">⏭</button>
      <select id="speed" title="Speed"><option value="0.75">0.75×</option><option value="1" selected>1×</option><option value="1.25">1.25×</option><option value="1.5">1.5×</option><option value="2">2×</option></select>
      <button id="voiceOn" class="toggle on" aria-pressed="true" title="Turn spoken narration on or off (N)">🔊 Narration on</button>
      <select id="voice" title="Narrator voice (Amy unless you choose another; female voices marked ♀)"></select>
      <span id="counter"></span>
    </div>
    <div id="timeline" title="Jump to a step"></div>
    <div class="legend"><span style="--c:var(--cur)">current</span><span style="--c:var(--sel)">selected / window</span><span style="--c:var(--ok)">done / match</span><span style="--c:var(--bad)">rejected</span><span style="--c:var(--alt)">special</span></div>
    <div class="kbd"><kbd>Space</kbd> play/pause · <kbd>←</kbd> <kbd>→</kbd> step · <kbd>1</kbd>–<kbd>9</kbd> pick scenario · <kbd>N</kbd> narration on/off</div>
    <details class="code card"><summary>C++ solution ({v['v']})</summary><pre class="cpp"><code id="cppcode">{html.escape(solution_src)}</code></pre></details>
  </section>

  <section class="tab" id="tab-cx">
    <div class="cxgrid" id="cx-cards"></div>
    {compare_table(vs, v)}
    <div class="card md" style="margin-top:18px"><h3>How the cost adds up</h3>{md_to_html(v['approach'])}</div>
  </section>
</main>
<script src="https://jk-boot-up.github.io/voice/amy.js"></script>
<script src="https://jk-boot-up.github.io/player/player.js"></script>
<script>
window.PROBLEM = {json.dumps(meta)};
{JS}</script>
<script>
function trace(A) {{
{v['trace'].strip()}
}}
</script>
</body>
</html>
"""


def variants_table(p, vs, link_prefix=""):
    rows = "\n".join(
        f"| [{v['dir']}]({link_prefix}{v['dir']}/README.md) | {v['name']} | `{v['cx']['time']}` | `{v['cx']['space']}` | [▶ animation]({link_prefix}{v['dir']}/animation/index.html) |"
        for v in vs)
    return "| Project | Approach | Time | Space | Animation |\n|---------|----------|------|-------|-----------|\n" + rows


def problem_readme(p, vs):
    return f"""# {p['num']}. {p['title']}

**Difficulty:** {p['diff']} &nbsp;|&nbsp; **Topic:** {p['topic']} &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/{p['slug']}/)

## Problem

{p['spec'].strip()}

## Solutions

{"Each folder below is a separate, self-contained C++ project, ordered from the simplest idea to the most efficient one." if len(vs) > 1 else "The folder below is a self-contained C++ project."}
Open any of them on its own: it has its own build files, README, tests and animation, and a step-by-step guide on how to run it
(`HOW_TO_RUN.md`, `.html` and `.pdf`).

{variants_table(p, vs)}
"""


INTERVIEW = """**In an interview**, use the hash table of the standard library. The algorithm stays the same:

| Here | Standard library |
|------|------------------|
| `MyHashMap<K, V> map;` | `std::unordered_map<K, V> map;` |
| `MyHashSet<T> set;` | `std::unordered_set<T> set;` |
| `map[key]`, `map.at(key)`, `contains`, `erase`, `size`, `empty` | the same |
| `std::optional<V> v = map.get(key);` | `auto it = map.find(key);`, then `it != map.end()` and `it->second` |
| `V* v = map.find(key);` | the same `find`; it returns an iterator instead of a pointer |
| `map.getOrDefault(key, x)` | `auto it = map.find(key);`, then `it == map.end() ? x : it->second` |
| `map.putIfAbsent(key, value)` | `map.try_emplace(key, value).second` |
| `for (const auto& e : map)` with `e.key`, `e.value` | `for (const auto& [key, value] : map)` |

`std::unordered_map` has no ready-made hash for `std::vector` or `std::pair` keys; pass your own hash function, or use `std::map`."""


def variant_readme(p, vs, v):
    others = [o for o in vs if o is not v]
    see_also = ("\n## Other approaches\n\n" + "\n".join(f"* [{o['dir']}](../{o['dir']}/README.md): {o['name']} (`{o['cx']['time']}` time, `{o['cx']['space']}` space)" for o in others) + "\n") if others else ""
    hs = helpers_for(v)
    notes = []
    if "my_hash_map" in hs:
        notes.append("Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), "
                     "instead of `std::unordered_map`.")
        notes.append(INTERVIEW)
    if "list_node" in hs or "tree_node" in hs:
        notes.append("Nodes are plain pointers, as on LeetCode, where nobody frees them. Here they are freed when the program ends.")
    notes = "".join(f"\n{n}\n" for n in notes)
    rows = "".join(f"| `src/{h}.hpp` | {HELPER_TEXT[h]} |\n" for h in hs)
    hash_row = "| `tests/my_hash_map_test.cpp` | Tests of the hash table |\n" if "my_hash_map" in hs else ""
    return f"""# {p['num']}. {p['title']} — {v['v']}: {v['name']}

**Difficulty:** {p['diff']} &nbsp;|&nbsp; **Topic:** {p['topic']} &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/{p['slug']}/)

## Problem

{p['spec'].strip()}

## Approach: {v['name']}

> {v['idea']}

{v['approach'].strip()}
{notes}
## Project layout

| Path | Contents |
|------|----------|
| `src/{v['file']}.hpp` | Solution |
{rows}| `tests/{v['file']}_test.cpp` | Tests |
{hash_row}| `tests/check.hpp` | Small test framework, no installation needed |
| `animation/index.html` | Animated walkthrough with spoken narration |
| `HOW_TO_RUN.md`, `.html`, `.pdf` | How to run this project, step by step |

## Build and test

Step-by-step guide: [Markdown](HOW_TO_RUN.md), [HTML](HOW_TO_RUN.html) or [PDF](HOW_TO_RUN.pdf).

This folder is a standalone project. It needs only a compiler with C++{STANDARD} support (GCC 11, Clang 14 or newer).

```bash
make            # builds and runs the tests
make sanitize   # the same with the address and undefined behaviour sanitizers
```

Or with CMake:

```bash
cmake -B build && cmake --build build && ctest --test-dir build --output-on-failure
```

## Animation

Open [`animation/index.html`](animation/index.html) in a browser. It has three tabs:

* **Problem:** the statement and the key idea.
* **Walkthrough:** pick a scenario and press **Play**. Each step is animated and read aloud by your browser's speech
  engine (use the 🔊 *Narration* button to turn the voice on or off; Amy reads unless you choose another voice from the list). Keys: space = play/pause, ← / → = step, 1–9 = scenario.
* **Complexity:** time and space cost, plotted against the common growth curves{", and compared with the other approaches" if others else ""}.

Switch between Light, Medium and Dark themes in the header.
{see_also}"""


HELPER_TEXT = {
    "list_node": "Linked list node", "tree_node": "Binary tree node", "my_hash_map": "Hash map written from scratch",
    "my_hash_set": "Hash set on top of it", "string_utils": "Small string functions such as `split` and `join`",
    "container_utils": "`takeTop`, `takeFront`, `takeBack`: read and remove in one call",
}


def generate_project(path):
    p = load(path)
    d, vs = ROOT / dir_name(p), p["versions"]
    files = {"README.md": problem_readme(p, vs)}
    for v in vs:
        solution = solution_file(v)
        f = {f"src/{v['file']}.hpp": solution, f"tests/{v['file']}_test.cpp": test_file(v), "tests/check.hpp": HELPERS["check"],
             "Makefile": MAKEFILE, "CMakeLists.txt": CMAKE.replace("__NAME__", f"p{p['num']:04d}_{v['v']}"), ".gitignore": GITIGNORE,
             "README.md": variant_readme(p, vs, v), "animation/index.html": animation_html(p, vs, v, solution)}
        for h in helpers_for(v):
            f[f"src/{h}.hpp"] = HELPERS[h]
        if "my_hash_map" in helpers_for(v):
            f["tests/my_hash_map_test.cpp"] = HASH_TEST
        tests = {Path(name).stem: text for name, text in f.items() if name.endswith("_test.cpp")}
        f.update(run_guide.files(run_guide.variant_guide(f"{p['num']}. {p['title']}", dir_name(p), v["dir"], v["name"], tests,
                                                         v["trace"].count("A.scenario("))))
        files.update({f"{v['dir']}/{name}": text for name, text in f.items()})
    for name, text in files.items():
        write(d / name, text)
    # these folders belong to the generator: remove what it no longer produces, but keep the build output of current versions
    current = {v["dir"] for v in vs}
    for old in d.rglob("*"):
        rel = old.relative_to(d)
        kept = rel.as_posix() in files or "build" in rel.parts and rel.parts[0] in current
        if old.is_file() and not kept:
            old.unlink()
    for old in sorted(d.rglob("*"), reverse=True):
        if old.is_dir() and not any(old.iterdir()):
            old.rmdir()
    return p


ROOT_MAKEFILE = """# make test                     tests every project, several at a time (JOBS=n sets how many)
# make test ONLY='0001-* 0015-*'  tests only these problems
# make clean                    removes all build output
JOBS ?= $(shell getconf _NPROCESSORS_ONLN 2>/dev/null || echo 4)
ONLY ?= *

.PHONY: test clean
test:
\t@python3 tools/test_all.py --jobs $(JOBS) $(ONLY:%='%')

clean:
\t@rm -rf [0-9]*/v*/build
"""


def generate_root(probs):
    ordered = learning_order(probs)
    data = []
    for i, p in enumerate(ordered, 1):
        data.append({"i": i, "num": p["num"], "title": p["title"], "diff": p["diff"], "topic": p["topic"], "dir": dir_name(p),
                     "stage": STAGE_OF[p["topic"]], "companies": COMPANIES.get(p["num"], 0),
                     "versions": [{"v": v["v"], "dir": v["dir"], "name": v["name"], "time": v["cx"]["time"], "space": v["cx"]["space"]} for v in p["versions"]]})
    page = (TOOLS / "engine" / "index_template.html").read_text()
    write(ROOT / "index.html", page.replace("__DATA__", json.dumps(data)).replace("__STAGES__", json.dumps([s[:2] for s in STAGES])))
    write(ROOT / "Makefile", ROOT_MAKEFILE)
    write(ROOT / ".gitignore", GITIGNORE)
    write(ROOT / ".gitattributes", "*.pdf binary\n")
    for name, text in run_guide.files(run_guide.root_guide(len(probs), sum(len(p["versions"]) for p in probs))).items():
        write(ROOT / name, text)
    head = ("| # | LeetCode | Problem | Difficulty | Companies | Approaches (time, space) |\n"
            "|---|----------|---------|------------|-----------|--------------------------|")
    rows, stage = [], -1
    for i, p in enumerate(ordered, 1):
        if STAGE_OF[p["topic"]] != stage:
            stage = STAGE_OF[p["topic"]]
            rows.append(f"\n### Stage {stage + 1}: {STAGES[stage][0]}\n\n{STAGES[stage][1]}\n\n{head}")
        d = dir_name(p)
        links = "<br>".join(f"[{v['dir']}]({d}/{v['dir']}/README.md) · [▶]({d}/{v['dir']}/animation/index.html) (`{v['cx']['time']}`, `{v['cx']['space']}`)" for v in p["versions"])
        rows.append(f"| {i} | {p['num']} | [{p['title']}]({d}/README.md) | {p['diff']} | {COMPANIES.get(p['num'], 0) or '–'} | {links} |")
    table = "\n".join(rows)
    write(ROOT / "README.md", f"""# LeetCode Top {len(probs)} interview problems — C++{STANDARD}

{len(probs)} problems with {sum(len(p['versions']) for p in probs)} solutions. The collection starts from LeetCode's **Top Interview 150** study plan,
followed by the most frequently asked interview classics (LeetCode 75, Blind 75, NeetCode 150, Top 100 Liked and other well-known
problems). The rest were chosen by how many companies ask them, most asked first.
Every solution approach is its own standalone C++ project:

```
0001-two-sum/
├── README.md                      problem statement and an index of the approaches
├── v1-brute-force/                standalone project: simplest approach
│   ├── README.md                  problem statement + this approach
│   ├── HOW_TO_RUN.md, .html, .pdf  how to run this project, step by step
│   ├── Makefile, CMakeLists.txt   build with either of them
│   ├── src/two_sum.hpp            C++{STANDARD} solution
│   ├── tests/two_sum_test.cpp     tests (check.hpp is a small test framework, nothing to install)
│   └── animation/index.html       narrated, animated walkthrough
└── v2-one-pass-hash-map/          standalone project: the next, more efficient approach (up to v5)
```

Solutions never use `std::unordered_map` / `std::unordered_set`. Projects that need hashing include `MyHashMap` and `MyHashSet`,
a small hash table written from scratch (bucket array, hash spreading, chaining, resizing), plus their own tests.

List and tree nodes are plain pointers, as on LeetCode. They are not freed, to keep the code about the algorithm.

Each `animation/index.html` is self-contained and works offline:

* **Problem** tab: statement, examples, key idea and approach.
* **Walkthrough** tab: several scenarios (examples and edge cases) animated step by step; each step is read aloud
  with the browser's Web Speech API (no audio files needed). Hash maps are drawn as real bucket arrays.
* **Complexity** tab: time and space complexity with a growth chart, compared across the problem's approaches.
* Light / Medium / Dark themes (remembered between visits), keyboard shortcuts, and links between approaches.

## Index

Open [`index.html`](index.html) in a browser for a searchable, filterable index that links to every problem, every
approach project and every animation. It can also be sorted by company count or LeetCode number. The table at the end of this
file lists the same links.

## How to run

Step-by-step guide for the whole collection: [Markdown](HOW_TO_RUN.md), [HTML](HOW_TO_RUN.html) or [PDF](HOW_TO_RUN.pdf).
Every version has its own guide in the same three formats, with its exact commands and the output to expect. In short:

A compiler with C++{STANDARD} support is all you need: GCC 11, Clang 14 (Xcode 14) or newer.

```bash
cd 0001-two-sum/v2-one-pass-hash-map && make    # one standalone project
make test ONLY='0001-* 0015-*'                  # some problems (run from the root folder)
make test                                       # everything, several projects at a time
```

## Regenerating

All projects are generated from `tools/problems/*.py` by `python3 tools/generate.py`; change the definitions, not the projects.
The shared animation player lives in `tools/engine/`; the hash table and the test framework in `tools/helpers/`.
The rules for the collection are in [`SPEC.md`](SPEC.md).

## Problems in the best order for learning

Work through the stages from top to bottom: each one builds on those before it. Within a stage, problems go from easy to hard, and
the ones asked by the most companies come first. *Companies* is the number of companies known to ask the problem.
{table}
""")


def main():
    paths = sorted((TOOLS / "problems").glob("p*.py"))
    only = {int(a) for a in sys.argv[1:]}
    with ProcessPoolExecutor() as pool:
        chosen = [f for f in paths if not only or int(f.stem[1:]) in only]
        done = {p["num"]: p for p in pool.map(generate_project, chosen, chunksize=20)}
    probs = [done.get(int(f.stem[1:])) or load(f) for f in paths]
    generate_root(probs)
    print(f"generated {len(done)} of {len(probs)} problems, {sum(len(p['versions']) for p in done.values())} versions")


if __name__ == "__main__":
    main()
