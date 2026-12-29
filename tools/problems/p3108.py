"""3108. Minimum Cost Walk in Weighted Graph"""

PROBLEM = dict(
    num=3108,
    slug='minimum-cost-walk-in-weighted-graph',
    title='Minimum Cost Walk in Weighted Graph',
    diff='Hard',
    topic='Union Find',
    spec=r"""
The cost of a walk is the bitwise AND of all its edge weights; edges and nodes may be repeated. For each query `[s, t]`, return the lowest cost of a walk from `s` to `t`, or -1 if none exists.

**Example**
```
n = 5, edges = [[0,1,7],[1,3,7],[1,2,1]], query = [[0,3],[3,4]] → [1,-1]
n = 3, edges = [[0,2,7],[0,1,15],[1,2,6],[1,2,1]], query = [[1,2]] → [0]
```

**Constraints**
* up to `10^5` nodes, edges and queries; `s != t`
""",
    test=r"""
static MinimumCostWalk solution;

TEST(examples) {
    expectEqual({1, -1}, solution.minimumCost(5, {{0, 1, 7}, {1, 3, 7}, {1, 2, 1}}, {{0, 3}, {3, 4}}));
    expectEqual({0}, solution.minimumCost(3, {{0, 2, 7}, {0, 1, 15}, {1, 2, 6}, {1, 2, 1}}, {{1, 2}}));
    expectEqual({-1}, solution.minimumCost(2, {}, {{0, 1}}));
    expectEqual({6, 4}, solution.minimumCost(4, {{0, 1, 6}, {2, 3, 12}, {3, 2, 5}}, {{0, 1}, {2, 3}}));
}
""",
    versions=[
        dict(
            name='Search each component',
            idea='Label the components with a breadth-first search and compute the AND on the way.',
            approach=r"""
**Adjacency lists.** Each search visits one component, looks at all its edges, and stores their AND under the component's number. Queries compare the labels.

* Time: **O(n + e + q)** — every edge is looked at twice.
* Space: **O(n + e)** — the adjacency lists.
""",
            code=r"""
class MinimumCostWalk {
public:
    std::vector<int> minimumCost(int n, const std::vector<std::vector<int>>& edges,
                                 const std::vector<std::vector<int>>& query) {
        std::vector<std::vector<std::vector<int>>> next(n);
        for (const std::vector<int>& e : edges) {
            next[e[0]].push_back({e[1], e[2]});
            next[e[1]].push_back({e[0], e[2]});
        }
        std::vector<int> label(n, -1);
        std::vector<int> cost;
        for (int start = 0; start < n; ++start) {
            if (label[start] >= 0) continue;
            int id = std::ssize(cost), all = -1;
            label[start] = id;
            std::queue<int> queue;
            queue.push(start);
            while (!queue.empty()) {
                for (const std::vector<int>& e : next[takeFront(queue)]) {
                    all &= e[1];
                    if (label[e[0]] >= 0) continue;
                    label[e[0]] = id;
                    queue.push(e[0]);
                }
            }
            cost.push_back(all);
        }
        std::vector<int> out(query.size());
        for (int i = 0; i < std::ssize(out); ++i)
            out[i] = label[query[i][0]] == label[query[i][1]] ? cost[label[query[i][0]]] : -1;
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(n, E, Q) {
  const N = [...Array(n).keys()].map(i => ({ id: i, label: i, x: Math.round(190 + 140 * Math.sin(2 * Math.PI * i / n)), y: Math.round(140 - 105 * Math.cos(2 * Math.PI * i / n)) })), L = new Array(n).fill(''), C = []; const V = h => A.graph('graph with weights', N, E.map(e => [e[0], e[1], e[2]]), { hl: h }); A.step('Search the graph group by group.', V({}), A.arr('group of each node', L)); for (let s = 0; s < n; s++) { if (L[s] !== '') continue; const g = C.length; let a = -1; L[s] = g; const q = [s]; while (q.length) { const x = q.shift(), w = E.filter(e => e[0] === x || e[1] === x); w.forEach(e => { a &= e[2]; const y = e[0] === x ? e[1] : e[0]; if (L[y] === '') { L[y] = g; q.push(y); } }); A.step(w.length ? `Node ${x}: edges with weights ${w.map(e => e[2]).join(', ')}, AND so far ${a}.` : `Node ${x} has no edges.`, V({ ...Object.fromEntries(L.map((l, i) => [i, l === g ? 'sel' : ''])), [x]: 'cur' }), A.arr('group of each node', L)); } C.push(a); } const o = Q.map(([s, t]) => { const r = L[s] === L[t] ? C[L[s]] : -1; A.step(r < 0 ? `${s} and ${t} are in different groups.` : `${s} and ${t} are both in group ${L[s]}: cost ${r}.`, V({ [s]: r < 0 ? 'bad' : 'ok', [t]: r < 0 ? 'bad' : 'ok' }), A.arr('group of each node', L)); return r; }); A.step('All queries are answered.', A.arr('Result', o));
}
A.scenario('Detour lowers the cost', '5 nodes', () => run(5, [[0, 1, 7], [1, 3, 7], [1, 2, 1]], [[0, 3], [3, 4]]));
""",
        ),
        dict(
            name='Union with the AND of all weights',
            idea='Edges may be repeated, so a walk can use every edge of its component; more ANDs never increase the cost.',
            approach=r"""
**One value per component.** Visiting all edges of the component gives the AND of all its weights, and no walk can be below that. Union-find stores this value at the root: joining combines both values and the new weight; an edge within a component only adds its weight.

* Time: **O(n + e + q)** — practically; nearly constant time per operation.
* Space: **O(n)** — parents and values.
""",
            code=r"""
class MinimumCostWalk {
public:
    std::vector<int> minimumCost(int n, const std::vector<std::vector<int>>& edges,
                                 const std::vector<std::vector<int>>& query) {
        std::vector<int> parent(n);
        std::vector<int> cost(n);
        for (int i = 0; i < n; ++i) parent[i] = i;
        std::fill(cost.begin(), cost.end(), -1);  // all bits set
        for (const std::vector<int>& e : edges) {
            int a = find(parent, e[0]), b = find(parent, e[1]);
            parent[a] = b;
            cost[b] &= cost[a] & e[2];
        }
        std::vector<int> out(query.size());
        for (int i = 0; i < std::ssize(out); ++i) {
            int a = find(parent, query[i][0]);
            out[i] = a == find(parent, query[i][1]) ? cost[a] : -1;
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
function run(n, E, Q) {
  const N = [...Array(n).keys()].map(i => ({ id: i, label: i, x: Math.round(190 + 140 * Math.sin(2 * Math.PI * i / n)), y: Math.round(140 - 105 * Math.cos(2 * Math.PI * i / n)) })), p = [...Array(n).keys()], c = p.map(() => -1), f = x => (p[x] === x ? x : f(p[x])), G = E.map(e => [e[0], e[1], e[2]]); const V = h => A.graph('graph with weights', N, G, { hl: h }), C = () => A.map('AND of each group', Object.fromEntries(p.map((_, i) => i).filter(i => f(i) === i && p.some((_, j) => j !== i && f(j) === i)).map(i => [p.map((_, j) => j).filter(j => f(j) === i).join(', '), `${c[i]} (${c[i].toString(2)})`]))); A.step('A walk may use all edges of its group, as often as needed.', V({})); for (const [a, b, w] of E) { const x = f(a), y = f(b); p[x] = y; c[y] &= c[x] & w; A.step(`Edge ${a}–${b} with weight ${w} (${w.toString(2)}): the group now has the value ${c[y]}.`, V({ [a]: 'cur', [b]: 'cur' }), C()); } const o = Q.map(([s, t]) => { const r = f(s) === f(t) ? c[f(s)] : -1; A.step(r < 0 ? `${s} and ${t} are not connected.` : `${s} and ${t} are in one group: cost ${r}.`, V({ [s]: r < 0 ? 'bad' : 'ok', [t]: r < 0 ? 'bad' : 'ok' }), C()); return r; }); A.step('All queries are answered.', A.arr('Result', o));
}
A.scenario('Detour lowers the cost', '5 nodes', () => run(5, [[0, 1, 7], [1, 3, 7], [1, 2, 1]], [[0, 3], [3, 4]]));
A.scenario('Two groups', '4 nodes', () => run(4, [[0, 1, 6], [2, 3, 12], [3, 2, 5]], [[0, 1], [2, 3], [1, 2]]));
""",
        ),
    ],
)
