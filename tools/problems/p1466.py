"""1466. Reorder Routes to Make All Paths Lead to the City Zero"""

PROBLEM = dict(
    num=1466,
    slug='reorder-routes-to-make-all-paths-lead-to-the-city-zero',
    title='Reorder Routes to Make All Paths Lead to the City Zero',
    diff='Medium',
    topic='Graph General',
    spec=r"""
`n` cities form a tree of `n - 1` one-way roads `connections[i] = [a, b]` (from `a` to `b`). Return the minimum number of roads to reverse
so that every city can reach city 0.

**Example**
```
n = 6, connections = [[0,1],[1,3],[2,3],[4,0],[4,5]] → 3
n = 5, connections = [[1,0],[1,2],[3,2],[3,4]]       → 2
```

**Constraints**
* `2 <= n <= 5 * 10^4`
""",
    test=r"""
static ReorderRoutes solution;

TEST(examples) {
    expectEqual(3, solution.minReorder(6, {{0, 1}, {1, 3}, {2, 3}, {4, 0}, {4, 5}}));
    expectEqual(2, solution.minReorder(5, {{1, 0}, {1, 2}, {3, 2}, {3, 4}}));
    expectEqual(0, solution.minReorder(3, {{1, 0}, {2, 0}}));
}
""",
    versions=[
        dict(
            name='Repeated passes over the roads',
            idea='Grow the set of reached cities until it contains all.',
            approach=r"""
**Without a graph.** A road with exactly one reached end leads to a new city. If the road points away from the reached side, it must be turned around. One pass can miss roads that become usable later, so the passes are repeated.

* Time: **O(n²)** — up to `n` passes over `n - 1` roads.
* Space: **O(n)** — one mark per city.
""",
            code=r"""
class ReorderRoutes {
public:
    int minReorder(int n, const std::vector<std::vector<int>>& connections) {
        std::vector<bool> reached(n);
        reached[0] = true;
        int count = 1, turned = 0;
        while (count < n) {
            for (const std::vector<int>& road : connections) {
                if (reached[road[0]] == reached[road[1]]) continue;
                if (reached[road[0]]) ++turned;
                reached[road[0]] = reached[road[1]] = true;
                ++count;
            }
        }
        return turned;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n, C, P) {
  const N = P.map(([x, y], i) => ({ id: i, label: String(i), x, y })), R = new Set([0]), K = {}; let t = 0, p = 0; const V = (h) => A.graph('roads', N, C.map(([a, b], i) => (K[i] === 'turned' ? [b, a, '', 'bad'] : [a, b, '', h === i ? 'cur' : K[i] ? 'ok' : ''])), { directed: true, hl: Object.fromEntries([...R].map(x => [x, 'ok'])) }); A.step('Only city 0 is reached.', V()); while (R.size < n) { p++; C.forEach(([a, b], i) => { if (R.has(a) === R.has(b)) { if (!R.has(a)) A.step(`Pass ${p}: neither ${a} nor ${b} is reached yet.`, V(i), A.vars({ turned: t })); return; } const o = R.has(a); if (o) t++; K[i] = o ? 'turned' : 'kept'; R.add(a); R.add(b); A.step(o ? `Pass ${p}: ${a}→${b} points away, turn it around.` : `Pass ${p}: ${a}→${b} points to the reached side.`, V(i), A.vars({ turned: t })); }); } A.step(`${t} road${t === 1 ? '' : 's'}.`, A.text('Result', t, 'ok'));
}
A.scenario('Six cities', 'five roads', () => run(6, [[0, 1], [1, 3], [2, 3], [4, 0], [4, 5]], [[180, 40], [100, 100], [180, 160], [40, 160], [260, 100], [340, 160]]));
A.scenario('Two passes', 'four roads', () => run(5, [[3, 4], [3, 2], [1, 2], [1, 0]], [[40, 100], [110, 100], [180, 100], [250, 100], [320, 100]]));
""",
        ),
        dict(
            name='DFS from city 0 counting outward roads',
            idea='Walk outward from city 0 ignoring direction; every road that points away from 0 must be flipped.',
            approach=r"""
**Signed adjacency.** Store each road in both directions, tagged `1` if it is an original road (pointing away from the walk) and `0` if it is
the reverse. DFS from 0: whenever we cross an original road outward, it points away from 0 and must be flipped.

* Time: **O(n)** — each road is seen twice.
* Space: **O(n)** — the adjacency lists.
""",
            code=r"""
class ReorderRoutes {
public:
    int minReorder(int n, const std::vector<std::vector<int>>& connections) {
        std::vector<std::vector<std::vector<int>>> adj(n);
        for (const std::vector<int>& c : connections) {
            adj[c[0]].push_back({c[1], 1});  // original direction: away from c[0]
            adj[c[1]].push_back({c[0], 0});
        }
        std::vector<bool> seen(n);
        std::stack<int> stack;
        stack.push(0);
        seen[0] = true;
        int flips = 0;
        while (!stack.empty()) {
            int u = stack.top();
            stack.pop();
            for (const std::vector<int>& e : adj[u]) {
                if (!seen[e[0]]) {
                    seen[e[0]] = true;
                    flips += e[1];
                    stack.push(e[0]);
                }
            }
        }
        return flips;
    }
};
""",
            trace=r"""
function run(n, con) {
  const nodes = [...Array(n)].map((_, i) => ({ id: i, label: i })), seen = new Set([0]), st = [0], flipped = []; let flips = 0;
  A.step('Walk outward from city 0, ignoring direction. A road pointing away from 0 along our walk must be reversed.', A.graph('roads', nodes, con.map(([a, b]) => [a, b]), { directed: true, hl: { 0: 'cur' } }));
  while (st.length) {
    const u = st.pop();
    for (const [a, b] of con) {
      if (a === u && !seen.has(b)) { seen.add(b); st.push(b); flips++; flipped.push([a, b]); A.step(`Road ${a} → ${b} points away from 0: reverse it. Flips: ${flips}.`, A.graph('roads', nodes, con.map(([x, y]) => (flipped.some(f => f[0] === x && f[1] === y) ? [y, x, '', 'ok'] : [x, y])), { directed: true, hl: Object.fromEntries([...seen].map(x => [x, x === b ? 'cur' : 'sel'])) })); }
      else if (b === u && !seen.has(a)) { seen.add(a); st.push(a); A.step(`Road ${a} → ${b} already points toward 0.`, A.graph('roads', nodes, con.map(([x, y]) => (flipped.some(f => f[0] === x && f[1] === y) ? [y, x, '', 'ok'] : [x, y])), { directed: true, hl: Object.fromEntries([...seen].map(x => [x, x === a ? 'cur' : 'sel'])) })); }
    }
  }
  A.step(`${flips} roads reversed; every city now reaches 0.`, A.text('Result', flips, 'ok'));
}
A.scenario('Six cities', 'connections = [[0,1],[1,3],[2,3],[4,0],[4,5]]', () => run(6, [[0, 1], [1, 3], [2, 3], [4, 0], [4, 5]]));
""",
        ),
    ],
)
