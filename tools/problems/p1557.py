"""1557. Minimum Number of Vertices to Reach All Nodes"""

PROBLEM = dict(
    num=1557,
    slug='minimum-number-of-vertices-to-reach-all-nodes',
    title='Minimum Number of Vertices to Reach All Nodes',
    diff='Medium',
    topic='Graph',
    spec=r"""
In a directed graph without cycles, return the smallest set of vertices from which all vertices can be reached, in any order.

**Example**
```
n = 6, [[0,1],[0,2],[2,5],[3,4],[4,2]] → [0,3]
n = 5, [[0,1],[2,1],[3,1],[1,4],[2,4]] → [0,2,3]
```

**Constraints**
* up to `10^5` vertices and edges
""",
    test=r"""
static VerticesToReachAll solution;

TEST(examples) {
    expectEqual({0, 3}, solution.findSmallestSetOfVertices(6, {{0, 1}, {0, 2}, {2, 5}, {3, 4}, {4, 2}}));
    expectEqual({0, 2, 3}, solution.findSmallestSetOfVertices(5, {{0, 1}, {2, 1}, {3, 1}, {1, 4}, {2, 4}}));
}
""",
    versions=[
        dict(
            name='Search an incoming edge',
            idea='Go through all edges for each vertex.',
            approach=r"""
**Without marks.** Stop as soon as an edge to this vertex is found.

* Time: **O(n · m)** — all edges for each vertex.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class VerticesToReachAll {
public:
    std::vector<int> findSmallestSetOfVertices(int n, const std::vector<std::vector<int>>& edges) {
        std::vector<int> out;
        for (int v = 0; v < n; ++v) {
            bool reached = false;
            for (const std::vector<int>& e : edges) {
                if (e[1] != v) continue;
                reached = true;
                break;
            }
            if (!reached) out.push_back(v);
        }
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(P, E) {
  const N = P.map(([x, y], i) => ({ id: i, x, y })), L = E.map(e => e.join('→')), O = [], H = {}; A.step('Search an incoming edge for each vertex.', A.graph('graph', N, E, { directed: true }), A.arr('edges', L, { noIdx: true })); P.forEach((_, v) => { const i = E.findIndex(e => e[1] === v); if (i < 0) O.push(v); H[v] = i < 0 ? 'ok' : 'sel'; A.step(i < 0 ? `Nobody leads to ${v}: choose it.` : `${v} is reached from ${E[i][0]}.`, A.graph('graph', N, E, { directed: true, hl: { ...H, [v]: i < 0 ? 'ok' : 'cur' } }), A.arr('edges', L, { noIdx: true, hl: { [i]: 'cur' } }), A.arr('chosen', O, { noIdx: true })); }); A.step(`${O.length} vertices.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two starts', '6 vertices', () => run([[50, 60], [50, 160], [160, 60], [360, 60], [260, 60], [160, 160]], [[0, 1], [0, 2], [2, 5], [3, 4], [4, 2]]));
""",
        ),
        dict(
            name='Vertices without incoming edges',
            idea='A vertex with an incoming edge can be reached from others; one without must be chosen.',
            approach=r"""
**Go backwards.** From any vertex, follow incoming edges backwards. Without cycles, this ends at a vertex without incoming edges, so these vertices are enough. Each of them is also necessary, because nobody else reaches it.

* Time: **O(n + m)** — one pass over the edges, one over the vertices.
* Space: **O(n)** — a mark per vertex.
""",
            code=r"""
class VerticesToReachAll {
public:
    std::vector<int> findSmallestSetOfVertices(int n, const std::vector<std::vector<int>>& edges) {
        std::vector<bool> reached(n);
        for (const std::vector<int>& e : edges) reached[e[1]] = true;
        std::vector<int> out;
        for (int v = 0; v < n; ++v)
            if (!reached[v]) out.push_back(v);
        return out;
    }
};
""",
            trace=r"""
function run(P, E) {
  const n = P.length, R = new Array(n).fill(''), N = P.map(([x, y], i) => ({ id: i, x, y })), H = {}; A.step('Mark every vertex with an incoming edge.', A.graph('graph', N, E, { directed: true }), A.arr('reached', R)); E.forEach(([a, b]) => { R[b] = '✓'; H[b] = 'sel'; A.step(`Edge ${a} → ${b}: ${b} is reached.`, A.graph('graph', N, E, { directed: true, hl: { ...H, [b]: 'cur' } }), A.arr('reached', R, { hl: { [b]: 'cur' } })); }); const O = R.flatMap((x, i) => (x ? [] : [i])); A.step(`Without a mark: ${O.join(', ')}.`, A.graph('graph', N, E, { directed: true, hl: { ...H, ...Object.fromEntries(O.map(i => [i, 'ok'])) } }), A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two starts', '6 vertices', () => run([[50, 60], [50, 160], [160, 60], [360, 60], [260, 60], [160, 160]], [[0, 1], [0, 2], [2, 5], [3, 4], [4, 2]]));
A.scenario('Three starts', '5 vertices', () => run([[40, 60], [160, 60], [160, 170], [40, 170], [290, 115]], [[0, 1], [2, 1], [3, 1], [1, 4], [2, 4]]));
""",
        ),
    ],
)
