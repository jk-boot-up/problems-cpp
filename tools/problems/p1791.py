"""1791. Find Center of Star Graph"""

PROBLEM = dict(
    num=1791,
    slug='find-center-of-star-graph',
    title='Find Center of Star Graph',
    diff='Easy',
    topic='Graph',
    spec=r"""
An undirected **star** graph has one centre connected to every other node, and no other edges. Given its edges, return the centre.

**Example**
```
[[1,2],[2,3],[4,2]]       → 2
[[1,2],[5,1],[1,3],[1,4]] → 1
```

**Constraints**
* `3 <= n <= 10^5`; the input is a valid star
""",
    test=r"""
static FindCenterOfStar solution;

TEST(examples) {
    expectEqual(2, solution.findCenter({{1, 2}, {2, 3}, {4, 2}}));
    expectEqual(1, solution.findCenter({{1, 2}, {5, 1}, {1, 3}, {1, 4}}));
    expectEqual(3, solution.findCenter({{1, 3}, {3, 2}}));
}
""",
    versions=[
        dict(
            name='Count the edges of each node',
            idea='Only the center belongs to all edges.',
            approach=r"""
**Degrees.** The graph has `n - 1` edges, and the center is part of each. All other nodes have one edge.

* Time: **O(n)** — one pass over the edges.
* Space: **O(n)** — the counters.
""",
            code=r"""
class FindCenterOfStar {
public:
    int findCenter(const std::vector<std::vector<int>>& edges) {
        std::vector<int> degree(edges.size() + 2);
        for (const std::vector<int>& edge : edges) {
            ++degree[edge[0]];
            ++degree[edge[1]];
        }
        int center = 1;
        while (degree[center] < std::ssize(edges)) ++center;
        return center;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(E, P) {
  const N = P.map(([x, y], i) => ({ id: i + 1, label: String(i + 1), x, y })), D = Array(E.length + 2).fill(0); D[0] = '–'; A.step('Count the edges of each node.', A.graph('graph', N, E), A.arr('degree', D)); E.forEach(([a, b], i) => { D[a]++; D[b]++; A.step(`Edge ${a}–${b}.`, A.graph('graph', N, E.map((e, j) => [...e, '', j === i ? 'cur' : ''])), A.arr('degree', D, { hl: { [a]: 'cur', [b]: 'cur' } })); }); const c = D.indexOf(E.length); A.step(`Node ${c} has all ${E.length} edges.`, A.graph('graph', N, E, { hl: { [c]: 'ok' } }), A.arr('degree', D, { hl: { [c]: 'ok' } }), A.text('Result', c, 'ok'));
}
A.scenario('Five nodes', '[[1,2],[5,1],[1,3],[1,4]]', () => run([[1, 2], [5, 1], [1, 3], [1, 4]], [[150, 100], [60, 40], [240, 40], [240, 160], [60, 160]]));
""",
        ),
        dict(
            name='Compare two edges',
            idea='The centre is in every edge, so it is the endpoint the first two edges share.',
            approach=r"""
**Shared endpoint.** Every edge touches the centre and no other node appears twice, so the node common to `edges[0]` and `edges[1]` is the
centre.

* Time: **O(1)** — only two edges are read.
* Space: **O(1)**.
""",
            code=r"""
class FindCenterOfStar {
public:
    int findCenter(const std::vector<std::vector<int>>& edges) {
        int a = edges[0][0], b = edges[0][1];
        return a == edges[1][0] || a == edges[1][1] ? a : b;
    }
};
""",
            trace=r"""
function run(edges) {
  const ids = [...new Set(edges.flat())], nodes = ids.map(id => ({ id }));
  A.step('In a star, the centre is an endpoint of every edge.', A.graph('graph', nodes, edges));
  const [a, b] = edges[0];
  A.step(`The first edge is ${a}–${b}: the centre is ${a} or ${b}.`, A.graph('graph', nodes, edges, { hl: { [a]: 'cur', [b]: 'cur' } }));
  const c = edges[1].includes(a) ? a : b;
  A.step(`The second edge is ${edges[1][0]}–${edges[1][1]}; it shares ${c}.`, A.graph('graph', nodes, edges, { hl: { [c]: 'ok' } }));
  A.step(`The centre is ${c}.`, A.text('Result', c, 'ok'));
}
A.scenario('Example', '[[1,2],[5,1],[1,3],[1,4]]', () => run([[1, 2], [5, 1], [1, 3], [1, 4]]));
""",
        ),
    ],
)
