"""1443. Minimum Time to Collect All Apples in a Tree"""

PROBLEM = dict(
    num=1443,
    slug='minimum-time-to-collect-all-apples-in-a-tree',
    title='Minimum Time to Collect All Apples in a Tree',
    diff='Medium',
    topic='Tree',
    spec=r"""
A tree has the nodes `0 … n-1`; some hold an apple. Walking over an edge takes one second. Return the smallest time to collect all apples, beginning and ending at node 0.

**Example**
```
n = 7, [[0,1],[0,2],[1,4],[1,5],[2,3],[2,6]], apples at 2, 4, 5 → 8
the same tree with apples at 2, 5 → 6
no apples → 0
```

**Constraints**
* up to `10^5` nodes
""",
    test=r"""
static CollectApples solution;

TEST(examples) {
    expectEqual(8, solution.minTime(7, {{0, 1}, {0, 2}, {1, 4}, {1, 5}, {2, 3}, {2, 6}},
                                    {false, false, true, false, true, true, false}));
    expectEqual(6, solution.minTime(7, {{0, 1}, {0, 2}, {1, 4}, {1, 5}, {2, 3}, {2, 6}},
                                    {false, false, true, false, false, true, false}));
    expectEqual(0, solution.minTime(7, {{0, 1}, {0, 2}, {1, 4}, {1, 5}, {2, 3}, {2, 6}},
                                    {false, false, false, false, false, false, false}));
    expectEqual(4, solution.minTime(4, {{0, 2}, {0, 3}, {1, 2}}, {false, true, false, false}));
}
""",
    versions=[
        dict(
            name='Ask every subtree',
            idea='A subtree costs its own time, plus 2 for the edge if it is needed at all.',
            approach=r"""
**Depth-first search.** Each call returns the time inside the subtree. If this is more than 0 or the child holds an apple, the way to the child is necessary: add 2.

* Time: **O(n)** — each node once.
* Space: **O(n)** — lists and recursion depth (a chain of `10^5` nodes may need a larger stack).
""",
            code=r"""
class CollectApples {
public:
    int minTime(int n, const std::vector<std::vector<int>>& edges, const std::vector<bool>& hasApple) {
        std::vector<std::vector<int>> graph(n);
        for (const std::vector<int>& e : edges) {
            graph[e[0]].push_back(e[1]);
            graph[e[1]].push_back(e[0]);
        }
        return time(graph, hasApple, 0, -1);
    }

private:
    int time(const std::vector<std::vector<int>>& graph, const std::vector<bool>& hasApple, int node, int parent) {
        int total = 0;
        for (int child : graph[node]) {
            if (child == parent) continue;
            int inside = time(graph, hasApple, child, node);
            if (inside > 0 || hasApple[child]) total += inside + 2;
        }
        return total;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(P, E, H) {
  const N = P.map(([x, y], i) => ({ id: i, label: H.includes(i) ? `${i} ●` : i, x, y })), D = {}; A.step('Ask each subtree for its time.', A.graph('tree (● = apple)', N, E)); const f = (u, p) => { let t = 0; const T = []; for (const [a, b] of E) { const v = a === u ? b : b === u ? a : -1; if (v < 0 || v === p) continue; const x = f(v, u); if (x || H.includes(v)) { t += x + 2; T.push(`${x} + 2 for ${v}`); } } D[u] = t || H.includes(u) ? 'ok' : 'sel'; A.step(`Node ${u}: ${T.length ? `${T.join(', ')}, together ${t}` : H.includes(u) ? 'an apple, nothing below' : 'nothing below'}.`, A.graph('tree (● = apple)', N, E, { hl: { ...D, [u]: 'cur' } }), A.vars({ time: t })); return t; }; const r = f(0, -1); A.step(`${r} seconds.`, A.text('Result', r, 'ok'));
}
A.scenario('Three apples', '7 nodes', () => run([[180, 30], [90, 110], [270, 110], [230, 190], [40, 190], [140, 190], [320, 190]], [[0, 1], [0, 2], [1, 4], [1, 5], [2, 3], [2, 6]], [2, 4, 5]));
""",
        ),
        dict(
            name='Climb up from each apple',
            idea='Each edge on the way from an apple to the root is used twice, but counted only once per direction.',
            approach=r"""
**Mark the needed nodes.** A breadth-first search gives the parent of each node. From every apple, go up until a node is reached that is already marked. Each newly marked node stands for the edge to its parent, which costs 2 seconds. No recursion, so deep trees are no problem.

* Time: **O(n)** — every node is marked at most once.
* Space: **O(n)** — lists, parents and marks.
""",
            code=r"""
class CollectApples {
public:
    int minTime(int n, const std::vector<std::vector<int>>& edges, const std::vector<bool>& hasApple) {
        std::vector<std::vector<int>> graph(n);
        for (const std::vector<int>& e : edges) {
            graph[e[0]].push_back(e[1]);
            graph[e[1]].push_back(e[0]);
        }
        std::vector<int> parent(n);
        std::queue<int> queue;
        queue.push(0);
        while (!queue.empty()) {
            int u = queue.front();
            queue.pop();
            for (int v : graph[u]) {
                if (v == parent[u]) continue;
                parent[v] = u;
                queue.push(v);
            }
        }
        std::vector<bool> marked(n);
        marked[0] = true;
        int time = 0;
        for (int i = 0; i < n; ++i) {
            if (!hasApple[i]) continue;
            for (int u = i; !marked[u]; u = parent[u]) {
                marked[u] = true;
                time += 2;
            }
        }
        return time;
    }
};
""",
            trace=r"""
function run(P, E, H) {
  const n = P.length, p = [0], q = [0], M = { 0: 'ok' }, N = P.map(([x, y], i) => ({ id: i, label: H.includes(i) ? `${i} ●` : i, x, y })); let t = 0; for (const u of q) for (const [a, b] of E) { const v = a === u ? b : b === u ? a : -1; if (v >= 0 && p[v] === undefined) { p[v] = u; q.push(v); } } const G = h => A.graph('tree (● = apple)', N, E, { hl: { ...M, ...h } }); A.step('Nodes with an apple are marked with a dot.', G({})); A.step('A search from node 0 finds all parents.', A.arr('parent', p)); for (const i of H) { if (M[i]) A.step(`Node ${i} is already on a way.`, G({}), A.vars({ time: t })); for (let u = i; !M[u]; u = p[u]) { t += 2; A.step(`From node ${u} up to ${p[u]}: 2 more seconds.`, G({ [u]: 'cur' }), A.vars({ time: t })); M[u] = 'ok'; } } A.step(H.length ? 'All apples can be reached on the marked nodes.' : 'There is nothing to collect.', G({}), A.vars({ time: t })); A.step(`${t} seconds.`, A.text('Result', t, 'ok'));
}
A.scenario('Three apples', '7 nodes', () => run([[180, 30], [90, 110], [270, 110], [230, 190], [40, 190], [140, 190], [320, 190]], [[0, 1], [0, 2], [1, 4], [1, 5], [2, 3], [2, 6]], [2, 4, 5]));
A.scenario('Two apples', '7 nodes', () => run([[180, 30], [90, 110], [270, 110], [230, 190], [40, 190], [140, 190], [320, 190]], [[0, 1], [0, 2], [1, 4], [1, 5], [2, 3], [2, 6]], [2, 5]));
""",
        ),
    ],
)
