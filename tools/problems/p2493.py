"""2493. Divide Nodes Into the Maximum Number of Groups"""

PROBLEM = dict(
    num=2493,
    slug='divide-nodes-into-the-maximum-number-of-groups',
    title='Divide Nodes Into the Maximum Number of Groups',
    diff='Hard',
    topic='Graph BFS',
    spec=r"""
Divide the nodes `1 … n` into groups numbered from 1 so that every edge connects two groups with neighbouring numbers. Return the largest possible number of groups, or -1.

**Example**
```
n = 6, edges = [[1,2],[1,4],[1,5],[2,6],[2,3],[4,6]] → 4
n = 3, edges = [[1,2],[2,3],[3,1]]                   → -1
```

**Constraints**
* `1 <= n <= 500`, up to `10^4` edges; the graph need not be connected
""",
    test=r"""
static MaximumGroups solution;

TEST(examples) {
    expectEqual(4, solution.magnificentSets(6, {{1, 2}, {1, 4}, {1, 5}, {2, 6}, {2, 3}, {4, 6}}));
    expectEqual(-1, solution.magnificentSets(3, {{1, 2}, {2, 3}, {3, 1}}));
    expectEqual(5, solution.magnificentSets(5, {{1, 2}, {3, 4}}));
    expectEqual(3, solution.magnificentSets(4, {{1, 2}, {2, 3}, {3, 4}, {4, 1}}));
}
""",
    versions=[
        dict(
            name='All distances with Floyd-Warshall',
            idea='The number of groups of a component is its largest distance plus 1.',
            approach=r"""
**Distance matrix.** Compute the shortest distances between all pairs. If for some node both ends of an edge have the same distance from it, there is an odd cycle. The longest distance within a component plus 1 is its number of levels from the best start.

* Time: **O(n³)** — three loops, plus all edges for every node.
* Space: **O(n²)** — the matrix.
""",
            code=r"""
class MaximumGroups {
public:
    int magnificentSets(int n, const std::vector<std::vector<int>>& edges) {
        int far = 1'000'000, total = 0;
        std::vector<std::vector<int>> d(n, std::vector<int>(n));
        for (int i = 0; i < n; ++i) {
            std::fill(d[i].begin(), d[i].end(), far);
            d[i][i] = 0;
        }
        for (const std::vector<int>& e : edges) d[e[0] - 1][e[1] - 1] = d[e[1] - 1][e[0] - 1] = 1;
        for (int k = 0; k < n; ++k)
            for (int i = 0; i < n; ++i)
                for (int j = 0; j < n; ++j) d[i][j] = std::min(d[i][j], d[i][k] + d[k][j]);
        std::vector<bool> done(n);
        for (int i = 0; i < n; ++i) {
            for (const std::vector<int>& e : edges)
                if (d[i][e[0] - 1] < far && d[i][e[0] - 1] == d[i][e[1] - 1]) return -1;
            if (done[i]) continue;
            int longest = 0;
            for (int a = 0; a < n; ++a) {
                if (d[i][a] == far) continue;
                done[a] = true;
                for (int x : d[a])
                    if (x < far) longest = std::max(longest, x);
            }
            total += longest + 1;
        }
        return total;
    }
};
""",
            tc='n3',
            sc='n2',
            trace=r"""
function run(P, E) {
  const n = P.length, D = P.map((_, i) => P.map((_, j) => (i === j ? 0 : Infinity))), S = () => D.map(r => r.map(x => (x === Infinity ? '' : x))); E.forEach(([a, b]) => (D[a - 1][b - 1] = D[b - 1][a - 1] = 1)); const G = A.graph('graph', P.map(([x, y], i) => ({ id: i + 1, label: i + 1, x, y })), E); A.step('Distances of the direct edges. Row and column i stand for node i + 1.', G, A.grid('distance', S())); for (let k = 0; k < n; k++) { const h = {}; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (D[i][k] + D[k][j] < D[i][j]) { D[i][j] = D[i][k] + D[k][j]; h[`${i},${j}`] = 'ok'; } A.step(`Allow ways through node ${k + 1}: ${Object.keys(h).length} distances improve.`, A.grid('distance', S(), { hl: h })); } const bad = E.some(([a, b]) => D.some(r => r[a - 1] < Infinity && r[a - 1] === r[b - 1])); if (bad) { A.step('Both ends of some edge are equally far from a node: odd cycle.', A.text('Result', -1, 'bad')); return; } const X = new Set(); let t = 0; for (let i = 0; i < n; i++) { if (X.has(i)) continue; const C = D[i].flatMap((x, j) => (x < Infinity ? [j] : [])); C.forEach(j => X.add(j)); const m = Math.max(...C.flatMap(a => C.map(b => D[a][b]))); t += m + 1; A.step(`Component ${C.map(j => j + 1).join(', ')}: longest distance ${m}, so ${m + 1} groups.`, A.grid('distance', S(), { hl: Object.fromEntries(C.flatMap(a => C.filter(b => D[a][b] === m).map(b => [`${a},${b}`, 'ok']))) }), A.vars({ total: t })); } A.step(`${t} groups.`, A.text('Result', t, 'ok'));
}
A.scenario('One component', '6 nodes', () => run([[190, 40], [90, 110], [30, 205], [270, 110], [340, 60], [180, 205]], [[1, 2], [1, 4], [1, 5], [2, 6], [2, 3], [4, 6]]));
""",
        ),
        dict(
            name='BFS from every node',
            idea='The BFS levels from a start node are valid groups; the best start gives the longest chain.',
            approach=r"""
**Levels.** In a BFS, an edge connects either neighbouring levels or two nodes of the same level. The second case means a cycle of odd length, so no division exists. Otherwise each start gives as many groups as levels, and more are impossible for that first node. Take the best start for every component and add the components. A component is identified by the smallest node reached.

* Time: **O(n · (n + e))** — one search per node.
* Space: **O(n + e)** — adjacency lists.
""",
            code=r"""
class MaximumGroups {
public:
    int magnificentSets(int n, const std::vector<std::vector<int>>& edges) {
        std::vector<std::vector<int>> next(n + 1);
        for (const std::vector<int>& e : edges) {
            next[e[0]].push_back(e[1]);
            next[e[1]].push_back(e[0]);
        }
        std::vector<int> best(n + 1);  // by smallest node of the component
        for (int start = 1; start <= n; ++start) {
            std::vector<int> level(n + 1);
            level[start] = 1;
            int smallest = start, last = 1;
            std::queue<int> queue;
            queue.push(start);
            while (!queue.empty()) {
                int node = queue.front();
                queue.pop();
                smallest = std::min(smallest, node);
                last = level[node];
                for (int to : next[node]) {
                    if (level[to] == level[node]) return -1;
                    if (level[to] > 0) continue;
                    level[to] = level[node] + 1;
                    queue.push(to);
                }
            }
            best[smallest] = std::max(best[smallest], last);
        }
        return std::accumulate(best.begin(), best.end(), 0);
    }
};
""",
            trace=r"""
function run(P, E) {
  const n = P.length, B = {}; const N = L => P.map(([x, y], i) => ({ id: i + 1, label: L && L[i + 1] ? `${i + 1}: ${L[i + 1]}` : i + 1, x, y })), K = ['', 'cur', 'ok', 'alt', 'sel']; A.step('Every node is the first group once.', A.graph('graph', N(), E)); for (let s = 1; s <= n; s++) { const L = { [s]: 1 }, q = [s]; for (const u of q) for (const [a, b] of E) { const v = a === u ? b : b === u ? a : 0; if (!v) continue; if (L[v] === L[u]) { A.step(`Start ${s}: ${u} and ${v} are both in group ${L[u]} but connected.`, A.graph('groups', N(L), E, { hl: { [u]: 'bad', [v]: 'bad' } })); A.step('There is an odd cycle, so no division exists.', A.graph('graph', N(), E)); A.step('Impossible.', A.text('Result', -1, 'bad')); return; } if (!L[v]) { L[v] = L[u] + 1; q.push(v); } } const m = Math.min(...q), l = L[q.at(-1)]; B[m] = Math.max(B[m] || 0, l); A.step(`Start ${s}: ${l} group${l > 1 ? 's' : ''}.`, A.graph('node: group', N(L), E, { hl: Object.fromEntries(q.map(v => [v, K[(L[v] - 1) % 4 + 1]])) }), A.map('best by smallest node of the component', B, { hl: m })); } const t = Object.values(B).reduce((a, b) => a + b); A.step(`Add the components: ${Object.values(B).join(' + ')} = ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('One component', '6 nodes', () => run([[190, 40], [90, 110], [30, 205], [270, 110], [340, 60], [180, 205]], [[1, 2], [1, 4], [1, 5], [2, 6], [2, 3], [4, 6]]));
A.scenario('Two components', '5 nodes', () => run([[40, 60], [130, 60], [130, 170], [260, 60], [260, 170]], [[1, 2], [2, 3], [4, 5]]));
A.scenario('Odd cycle', '4 nodes', () => run([[60, 110], [160, 40], [160, 180], [290, 110]], [[4, 2], [1, 2], [2, 3], [3, 1]]));
""",
        ),
    ],
)
