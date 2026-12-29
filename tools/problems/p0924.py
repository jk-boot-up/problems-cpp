"""924. Minimize Malware Spread"""

PROBLEM = dict(
    num=924,
    slug='minimize-malware-spread',
    title='Minimize Malware Spread',
    diff='Hard',
    topic='Union Find',
    spec=r"""
Malware spreads from the nodes in `initial` through all connected nodes of an undirected `graph` (adjacency matrix). Remove exactly one node from `initial` so that the fewest
nodes end up infected. Return it; on ties return the smallest index.

**Example**
```
[[1,1,0],[1,1,0],[0,0,1]], initial = [0,1] → 0
[[1,0,0],[0,1,0],[0,0,1]], initial = [0,2] → 0
[[1,1,1],[1,1,1],[1,1,1]], initial = [1,2] → 1
```

**Constraints**
* `2 <= n <= 300`
""",
    test=r"""
static MinimizeMalwareSpread solution;

TEST(examples) {
    expectEqual(0, solution.minMalwareSpread({{1, 1, 0}, {1, 1, 0}, {0, 0, 1}}, {0, 1}));
    expectEqual(0, solution.minMalwareSpread({{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, {0, 2}));
    expectEqual(1, solution.minMalwareSpread({{1, 1, 1}, {1, 1, 1}, {1, 1, 1}}, {1, 2}));
    expectEqual(2, solution.minMalwareSpread({{1, 0, 0, 0}, {0, 1, 0, 0}, {0, 0, 1, 1}, {0, 0, 1, 1}}, {0, 2}));
}
""",
    versions=[
        dict(
            name='Simulate every removal',
            idea='Leave out each infected node in turn, spread the malware, and count.',
            approach=r"""
**Brute force.** For each candidate, run a graph search from all other infected nodes and count the reached nodes. Trying candidates in increasing order settles ties.

* Time: **O(k · n²)** — one search over the matrix per infected node.
* Space: **O(n)** — visited marks.
""",
            code=r"""
class MinimizeMalwareSpread {
public:
    int minMalwareSpread(const std::vector<std::vector<int>>& graph, const std::vector<int>& initial) {
        std::vector<int> nodes = initial;
        std::sort(nodes.begin(), nodes.end());
        int best = nodes[0], fewest = INT_MAX;
        for (int removed : nodes) {
            std::vector<bool> sick(graph.size());
            int count = 0;
            for (int x : nodes)
                if (x != removed) count += spread(graph, x, sick);
            if (count < fewest) {
                fewest = count;
                best = removed;
            }
        }
        return best;
    }

private:
    int spread(const std::vector<std::vector<int>>& graph, int x, std::vector<bool>& sick) {
        if (sick[x]) return 0;
        sick[x] = true;
        int count = 1;
        for (int y = 0; y < std::ssize(graph); ++y)
            if (graph[x][y] == 1) count += spread(graph, y, sick);
        return count;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(n, ed, init) {
  const nodes = [...Array(n).keys()].map(i => ({ id: i })); let best = -1, few = Infinity; A.step('Cure each infected node in turn and let the malware spread.', A.graph('network', nodes, ed, { hl: Object.fromEntries(init.map(x => [x, 'bad'])) }));
  for (const r of init.slice().sort((a, b) => a - b)) { const s = new Set(), st = init.filter(x => x !== r); st.forEach(x => s.add(x)); while (st.length) { const x = st.pop(); ed.forEach(([a, b]) => { const y = a === x ? b : b === x ? a : -1; if (y >= 0 && !s.has(y)) { s.add(y); st.push(y); } }); } if (s.size < few) { few = s.size; best = r; } A.step(`Without ${r}, ${s.size} node${s.size === 1 ? '' : 's'} end up infected.`, A.graph('network', nodes, ed, { hl: { ...Object.fromEntries([...s].map(x => [x, 'bad'])), ...(s.has(r) ? {} : { [r]: 'ok' }) } }), A.vars({ best, fewest: few })); }
  A.step(`Remove node ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Save the larger component', '6 nodes', () => run(6, [[0, 1], [2, 3], [3, 4]], [0, 2]));
""",
        ),
        dict(
            name='Component sizes and infected counts',
            idea='Removing a node only helps if it is the sole infected node of its component; pick the largest such component.',
            approach=r"""
**Think in components.** Union connected nodes. If a component has two infected nodes, it falls either way. If it has exactly one, removing that node saves the entire
component. Go through `initial` and take the node saving the most, preferring the smaller index. If nobody saves anything, that is just the
smallest index.

* Time: **O(n²)** — reading the matrix.
* Space: **O(n)** — the union–find.
""",
            code=r"""
class MinimizeMalwareSpread {
public:
    int minMalwareSpread(const std::vector<std::vector<int>>& graph, const std::vector<int>& initial) {
        int n = std::ssize(graph);
        std::vector<int> parent(n);
        std::vector<int> size(n);
        std::vector<int> infected(n);
        for (int i = 0; i < n; ++i) parent[i] = i;
        for (int i = 0; i < n; ++i)
            for (int j = i + 1; j < n; ++j)
                if (graph[i][j] == 1) parent[find(parent, i)] = find(parent, j);
        for (int i = 0; i < n; ++i) ++size[find(parent, i)];
        for (int x : initial) ++infected[find(parent, x)];
        int best = -1, saved = -1;
        for (int x : initial) {
            int root = find(parent, x), s = infected[root] == 1 ? size[root] : 0;
            if (s > saved || (s == saved && x < best)) {
                saved = s;
                best = x;
            }
        }
        return best;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
""",
            trace=r"""
function run(n, ed, init) {
  const comp = []; const seen = new Set(), nodes = [...Array(n).keys()].map(i => ({ id: i })), sick = Object.fromEntries(init.map(x => [x, 'bad']));
  A.step(`Red nodes are infected: ${init.join(', ')}. Which one should be cured?`, A.graph('network', nodes, ed, { hl: sick }));
  for (let i = 0; i < n; i++) if (!seen.has(i)) { const c = [], st = [i]; seen.add(i); while (st.length) { const x = st.pop(); c.push(x); ed.forEach(([a, b]) => { const y = a === x ? b : b === x ? a : -1; if (y >= 0 && !seen.has(y)) { seen.add(y); st.push(y); } }); } comp.push(c); const inf = c.filter(x => init.includes(x)); A.step(`Component {${c}}: size ${c.length}, ${inf.length} infected. ${inf.length === 1 ? `Curing ${inf[0]} saves it.` : inf.length ? 'One cure cannot save it.' : 'Already safe.'}`, A.graph('network', nodes, ed, { hl: { ...Object.fromEntries(c.map(x => [x, 'sel'])), ...sick } })); }
  let best = -1, sv = -1; for (const x of init) { const c = comp.find(k => k.includes(x)), s = c.filter(y => init.includes(y)).length === 1 ? c.length : 0; if (s > sv || (s === sv && x < best)) { sv = s; best = x; } A.step(`Removing ${x} saves ${s}. Best so far: ${best}.`, A.graph('network', nodes, ed, { hl: { ...sick, [x]: 'cur' } }), A.vars({ best, saved: sv })); }
  A.step(`Remove node ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Save the larger component', '6 nodes', () => run(6, [[0, 1], [2, 3], [3, 4]], [0, 2]));
A.scenario('Two infected together', '3 nodes', () => run(3, [[0, 1]], [0, 1]));
""",
        ),
    ],
)
