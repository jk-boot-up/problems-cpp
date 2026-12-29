"""2858. Minimum Edge Reversals So Every Node Is Reachable"""

PROBLEM = dict(
    num=2858,
    slug='minimum-edge-reversals-so-every-node-is-reachable',
    title='Minimum Edge Reversals So Every Node Is Reachable',
    diff='Hard',
    topic='Graph DFS',
    spec=r"""
A directed graph with `n` nodes would be a tree if its edges had no direction. For every node `i` on its own, return the minimum number of edges to reverse so that all nodes can be reached from `i`.

**Example**
```
n = 4, [[2,0],[2,1],[1,3]] → [1,1,0,2]
n = 3, [[1,2],[2,0]]       → [2,0,1]
```

**Constraints**
* `2 <= n <= 10^5`
""",
    test=r"""
static MinEdgeReversals solution;

TEST(examples) {
    expectEqual({1, 1, 0, 2}, solution.minEdgeReversals(4, {{2, 0}, {2, 1}, {1, 3}}));
    expectEqual({2, 0, 1}, solution.minEdgeReversals(3, {{1, 2}, {2, 0}}));
    expectEqual({0, 1}, solution.minEdgeReversals(2, {{0, 1}}));
}
""",
    versions=[
        dict(
            name='One search per node',
            idea='Walk the whole tree from each node and count the edges that point the wrong way.',
            approach=r"""
**Brute force.** A depth-first search from every node adds 1 for each edge used against its direction.

* Time: **O(n²)** — `n` walks over `n - 1` edges.
* Space: **O(n)** — adjacency and recursion.
""",
            code=r"""
class MinEdgeReversals {
    std::vector<std::vector<std::vector<int>>> adj;

public:
    std::vector<int> minEdgeReversals(int n, const std::vector<std::vector<int>>& edges) {
        adj = {};
        for (int i = 0; i < n; ++i) adj.emplace_back();
        for (const std::vector<int>& e : edges) {
            adj[e[0]].push_back({e[1], 0});
            adj[e[1]].push_back({e[0], 1});
        }
        std::vector<int> answer(n);
        for (int i = 0; i < n; ++i) answer[i] = walk(i, -1);
        return answer;
    }

private:
    int walk(int u, int parent) {
        int cost = 0;
        for (const std::vector<int>& e : adj[u])
            if (e[0] != parent) cost += e[1] + walk(e[0], u);
        return cost;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n, E, pos) {
  const N = pos.map(([x, y], i) => ({ id: i, x, y })), ans = []; A.step('Start a walk at every node.', A.graph('graph', N, E, { directed: true }));
  for (let r = 0; r < n; r++) { const bad = []; (function f(u, p) { E.forEach(([a, b]) => { if (a === u && b !== p) f(b, u); if (b === u && a !== p) { bad.push(`${a}→${b}`); f(a, u); } }); })(r, -1); ans.push(bad.length); A.step(`From ${r}: ${bad.length ? `reverse ${bad.join(', ')}` : 'every edge already points away'}.`, A.graph('graph', N, E, { directed: true, hl: { [r]: 'cur' } }), A.arr('answer', ans)); }
  A.step(`Answers: [${ans}].`, A.arr('Result', ans));
}
A.scenario('Four nodes', '2→0, 2→1, 1→3', () => run(4, [[2, 0], [2, 1], [1, 3]], [[80, 150], [260, 150], [170, 50], [260, 250]]));
""",
        ),
        dict(
            name='Reroot the tree',
            idea='Count reversals for one root; moving the root over an edge changes the count by exactly one.',
            approach=r"""
**Rerooting.** With root 0, every edge must point away from the root; those that do not cost 1. If the root moves from `u` to its neighbour `v`, only the edge between them changes its role: if it is `u → v` it now points the wrong way (+1), otherwise it is
now right (−1).

* Time: **O(n)** — two walks over the tree.
* Space: **O(n)** — adjacency and queue.
""",
            code=r"""
class MinEdgeReversals {
public:
    std::vector<int> minEdgeReversals(int n, const std::vector<std::vector<int>>& edges) {
        std::vector<std::vector<std::vector<int>>> adj(n);
        for (const std::vector<int>& e : edges) {
            adj[e[0]].push_back({e[1], 0});
            adj[e[1]].push_back({e[0], 1});  // going against the edge costs one reversal
        }
        std::vector<int> order(n);
        std::vector<int> parent(n);
        std::vector<int> answer(n);
        std::vector<int> cost(n);
        std::fill(parent.begin(), parent.end(), -1);
        for (int i = 0, size = 1; i < size; ++i) {
            int u = order[i];
            for (const std::vector<int>& e : adj[u]) {
                if (e[0] == parent[u]) continue;
                parent[e[0]] = u;
                cost[e[0]] = e[1];
                answer[0] += e[1];
                order[size++] = e[0];
            }
        }
        for (int i = 1; i < n; ++i) {
            int v = order[i];
            answer[v] = answer[parent[v]] + (cost[v] == 0 ? 1 : -1);
        }
        return answer;
    }
};
""",
            trace=r"""
function run(n, E, pos) {
  const N = pos.map(([x, y], i) => ({ id: i, x, y })), ans = new Array(n).fill('·'), adj = i => E.flatMap(([a, b]) => (a === i ? [[b, 0]] : b === i ? [[a, 1]] : [])), par = { 0: -1 }, cost = {}, ord = [0]; let s = 0; const V = hl => [A.graph('graph', N, E, { directed: true, hl }), A.arr('answer', ans)];
  A.step('First solve it for root 0: every edge must point away from it.', V({ 0: 'cur' })); for (let i = 0; i < ord.length; i++) for (const [v, c] of adj(ord[i])) if (v !== par[ord[i]]) { par[v] = ord[i]; cost[v] = c; s += c; ord.push(v); A.step(`Edge between ${ord[i]} and ${v} points ${c ? 'towards the root: one reversal' : 'away from the root: fine'}.`, V({ [ord[i]]: 'sel', [v]: c ? 'bad' : 'ok' }), A.vars({ reversals: s })); }
  ans[0] = s; A.step(`Root 0 needs ${s}.`, V({ 0: 'ok' })); for (const v of ord.slice(1)) { ans[v] = ans[par[v]] + (cost[v] ? -1 : 1); A.step(`Move the root from ${par[v]} to ${v}: only their edge changes, ${cost[v] ? 'and it is right now (−1)' : 'and it is wrong now (+1)'}.`, V({ [par[v]]: 'sel', [v]: 'cur' })); }
  A.step(`Answers: [${ans}].`, A.arr('Result', ans));
}
A.scenario('Four nodes', '2→0, 2→1, 1→3', () => run(4, [[2, 0], [2, 1], [1, 3]], [[80, 150], [260, 150], [170, 50], [260, 250]]));
A.scenario('A chain', '1→2→0', () => run(3, [[1, 2], [2, 0]], [[340, 90], [60, 90], [200, 90]]));
""",
        ),
    ],
)
