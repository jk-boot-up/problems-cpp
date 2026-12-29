"""1202. Smallest String With Swaps"""

PROBLEM = dict(
    num=1202,
    slug='smallest-string-with-swaps',
    title='Smallest String With Swaps',
    diff='Medium',
    topic='Union Find',
    spec=r"""
`pairs[i] = [a, b]` allows swapping the characters at positions `a` and `b`, any number of times. Return the smallest string (alphabetically) that can be reached.

**Example**
```
"dcab", [[0,3],[1,2]]       → "bacd"
"dcab", [[0,3],[1,2],[0,2]] → "abcd"
"cba",  [[0,1],[1,2]]       → "abc"
```

**Constraints**
* up to `10^5` characters and pairs
""",
    test=r"""
static SmallestStringWithSwaps solution;

TEST(examples) {
    expectEqual("bacd", solution.smallestStringWithSwaps("dcab", {{0, 3}, {1, 2}}));
    expectEqual("abcd", solution.smallestStringWithSwaps("dcab", {{0, 3}, {1, 2}, {0, 2}}));
    expectEqual("abc", solution.smallestStringWithSwaps("cba", {{0, 1}, {1, 2}}));
    expectEqual("zyx", solution.smallestStringWithSwaps("zyx", {}));
}
""",
    versions=[
        dict(
            name='DFS groups and sorting',
            idea='Find each connected group with a graph search, then sort its positions and letters.',
            approach=r"""
**Graph view.** Positions are nodes and pairs are edges. Collect a component, sort its indices and its letters, and match them in order.

* Time: **O(n log n + p)** — sorting all groups.
* Space: **O(n + p)** — neighbour lists.
""",
            code=r"""
class SmallestStringWithSwaps {
public:
    std::string smallestStringWithSwaps(const std::string& s, const std::vector<std::vector<int>>& pairs) {
        int n = std::ssize(s);
        std::vector<std::vector<int>> adj(n);
        for (const std::vector<int>& p : pairs) {
            adj[p[0]].push_back(p[1]);
            adj[p[1]].push_back(p[0]);
        }
        std::string out(n, '\0');
        std::vector<bool> seen(n);
        for (int i = 0; i < n; ++i) {
            if (seen[i]) continue;
            std::vector<int> group = {i};
            seen[i] = true;
            for (int k = 0; k < std::ssize(group); ++k) {
                for (int j : adj[group[k]]) {
                    if (seen[j]) continue;
                    seen[j] = true;
                    group.push_back(j);
                }
            }
            std::vector<char> letters;
            for (int j : group) letters.push_back(s[j]);
            std::sort(group.begin(), group.end());
            std::sort(letters.begin(), letters.end());
            for (int k = 0; k < std::ssize(group); ++k) out[group[k]] = letters[k];
        }
        return out;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(s, P) {
  const n = s.length, N = [...s].map((c, i) => ({ id: i, label: `${i}:${c}` })), seen = new Set(), out = new Array(n).fill('·'); A.step('Positions are nodes, allowed swaps are edges.', A.graph('swaps', N, P)); for (let i = 0; i < n; i++) { if (seen.has(i)) continue; const g = [i]; seen.add(i); for (let k = 0; k < g.length; k++) P.forEach(([a, b]) => { const y = a === g[k] ? b : b === g[k] ? a : -1; if (y >= 0 && !seen.has(y)) { seen.add(y); g.push(y); } }); A.step(`Component of ${i}: {${g}}.`, A.graph('swaps', N, P, { hl: Object.fromEntries(g.map(x => [x, 'cur'])) }), A.arr('result', out)); g.sort((a, b) => a - b); const L = g.map(j => s[j]).sort(); g.forEach((j, k) => (out[j] = L[k])); A.step(`Letters in order: ${L.join(', ')}.`, A.graph('swaps', N, P, { hl: Object.fromEntries(g.map(x => [x, 'ok'])) }), A.arr('result', out, { hl: Object.fromEntries(g.map(x => [x, 'ok'])) })); } A.step(`Result: "${out.join('')}".`, A.text('Result', out.join(''), 'ok'));
}
A.scenario('Two groups', '"dcab", pairs 0–3 and 1–2', () => run('dcab', [[0, 3], [1, 2]]));
""",
        ),
        dict(
            name='Union positions, sort each group',
            idea='Positions connected by swaps can hold their letters in any order, so sort them.',
            approach=r"""
**Groups of positions.** Union the two positions of every pair. Inside a group every order is possible, so give the smallest letter to the first position. One min-heap of letters per group is enough: walk over the string and take the next letter from the group of each position.

* Time: **O(n log n + p · α(n))** — heaps of letters and `p` unions.
* Space: **O(n)** — parents and heaps.
""",
            code=r"""
class SmallestStringWithSwaps {
    using MinHeap = std::priority_queue<char, std::vector<char>, std::greater<>>;

public:
    std::string smallestStringWithSwaps(const std::string& s, const std::vector<std::vector<int>>& pairs) {
        int n = std::ssize(s);
        std::vector<int> parent(n);
        std::iota(parent.begin(), parent.end(), 0);
        for (const std::vector<int>& p : pairs) parent[find(parent, p[0])] = find(parent, p[1]);
        std::vector<MinHeap> letters(n);
        for (int i = 0; i < n; ++i) letters[find(parent, i)].push(s[i]);
        std::string out;
        for (int i = 0; i < n; ++i) {
            MinHeap& heap = letters[find(parent, i)];
            out += heap.top();
            heap.pop();
        }
        return out;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
""",
            trace=r"""
function run(s, P) {
  const n = s.length, p = [...Array(n).keys()], f = x => { while (p[x] !== x) x = p[x]; return x; }, C = ['sel', 'alt', 'ok', 'cur']; const cl = () => { const r = [...new Set(p.map((_, i) => f(i)))]; return Object.fromEntries(p.map((_, i) => [i, C[r.indexOf(f(i)) % 4]])); }; A.step('Every position starts as its own group.', A.chars('s', s)); P.forEach(([a, b]) => { p[f(a)] = f(b); A.step(`Positions ${a} and ${b} can be swapped: join their groups.`, A.chars('s', s, { hl: cl() })); }); const out = new Array(n).fill('·'); for (const g of [...new Set(p.map((_, i) => f(i)))]) { const ix = p.map((_, i) => i).filter(i => f(i) === g), L = ix.map(i => s[i]).sort(); ix.forEach((i, k) => (out[i] = L[k])); A.step(`Group {${ix}} has the letters ${L.join(', ')}: fill them in in order.`, A.chars('s', s, { hl: Object.fromEntries(ix.map(i => [i, 'cur'])) }), A.arr('result', out, { hl: Object.fromEntries(ix.map(i => [i, 'ok'])) })); } A.step(`Result: "${out.join('')}".`, A.text('Result', out.join(''), 'ok'));
}
A.scenario('Two groups', '"dcab", pairs 0–3 and 1–2', () => run('dcab', [[0, 3], [1, 2]]));
A.scenario('Everything connected', '"dcab", three pairs', () => run('dcab', [[0, 3], [1, 2], [0, 2]]));
""",
        ),
    ],
)
