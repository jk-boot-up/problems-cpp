"""1971. Find if Path Exists in Graph"""

PROBLEM = dict(
    num=1971,
    slug='find-if-path-exists-in-graph',
    title='Find if Path Exists in Graph',
    diff='Easy',
    topic='Union Find',
    spec=r"""
Given an undirected graph with `n` nodes and a list of edges, return whether there is a path from `source` to `destination`.

**Example**
```
n = 3, edges = [[0,1],[1,2],[2,0]], source = 0, destination = 2 → true
n = 6, edges = [[0,1],[0,2],[3,5],[5,4],[4,3]], source = 0, destination = 5 → false
```

**Constraints**
* `1 <= n <= 2 * 10^5`, up to `2 * 10^5` edges
""",
    test=r"""
static FindIfPathExists solution;

TEST(examples) {
    expectTrue(solution.validPath(3, {{0, 1}, {1, 2}, {2, 0}}, 0, 2));
    expectFalse(solution.validPath(6, {{0, 1}, {0, 2}, {3, 5}, {5, 4}, {4, 3}}, 0, 5));
    expectTrue(solution.validPath(1, {}, 0, 0));
    expectTrue(solution.validPath(5, {{0, 4}, {4, 3}, {3, 1}}, 0, 1));
}
""",
    versions=[
        dict(
            name='Breadth-first search',
            idea='Spread from the source and look whether the destination is reached.',
            approach=r"""
**One search.** The neighbour lists contain each edge in both directions. This answers exactly one question; union–find can answer further ones without a new search.

* Time: **O(n + E)** — each node and each edge at most once per direction.
* Space: **O(n + E)** — neighbour lists, marks and queue.
""",
            code=r"""
class FindIfPathExists {
public:
    bool validPath(int n, const std::vector<std::vector<int>>& edges, int source, int destination) {
        std::vector<std::vector<int>> graph(n);
        for (const std::vector<int>& e : edges) {
            graph[e[0]].push_back(e[1]);
            graph[e[1]].push_back(e[0]);
        }
        std::vector<bool> seen(n);
        seen[source] = true;
        std::queue<int> queue;
        queue.push(source);
        while (!queue.empty() && !seen[destination]) {
            for (int next : graph[takeFront(queue)]) {
                if (seen[next]) continue;
                seen[next] = true;
                queue.push(next);
            }
        }
        return seen[destination];
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(P, E, s, t) {
  const N = P.map(([x, y], i) => ({ id: i, label: String(i), x, y })), S = { [s]: 'ok' }, Q = [s]; const V = h => [A.graph('graph', N, E, { hl: { [t]: 'alt', ...S, ...h } }), A.arr('queue', Q, { noIdx: true })]; A.step(`From ${s} to ${t}.`, V({})); while (Q.length && !S[t]) { const x = Q.shift(), L = [...new Set(E.flatMap(([a, b]) => (a === x ? [b] : b === x ? [a] : [])))].filter(y => !S[y]); L.forEach(y => { S[y] = 'ok'; Q.push(y); }); A.step(L.length ? `${x} leads to ${L.join(' and ')}.` : `${x} leads to nothing new.`, V({ [x]: 'cur' })); } A.step(S[t] ? `${t} is reached.` : `The queue is empty, ${t} was not reached.`, A.text('Result', !!S[t], S[t] ? 'ok' : 'bad'));
}
A.scenario('Two separate parts', '0 to 5', () => run([[60, 100], [140, 40], [140, 160], [220, 100], [300, 40], [300, 160]], [[0, 1], [0, 2], [3, 5], [5, 4], [4, 3]], 0, 5));
A.scenario('Reachable', '0 to 3', () => run([[60, 100], [140, 40], [140, 160], [220, 100], [300, 100]], [[0, 1], [0, 2], [2, 3], [3, 4]], 0, 3));
""",
        ),
        dict(
            name='Union–find',
            idea='Union the endpoints of every edge; a path exists iff source and destination end up in the same set.',
            approach=r"""
**Disjoint sets.** Start with every node in its own set. For each edge, merge the two endpoints' sets (union by size, with path halving in
`find`). Afterwards, compare the roots of `source` and `destination`.

* Time: **O((n + E) · α(n))** — practically linear.
* Space: **O(n)** — one parent per node.
""",
            code=r"""
class FindIfPathExists {
    std::vector<int> parent;
    std::vector<int> size;

public:
    bool validPath(int n, const std::vector<std::vector<int>>& edges, int source, int destination) {
        parent = std::vector<int>(n);
        size = std::vector<int>(n);
        for (int i = 0; i < n; ++i) {
            parent[i] = i;
            size[i] = 1;
        }
        for (const std::vector<int>& e : edges) union_(e[0], e[1]);
        return find(source) == find(destination);
    }

private:
    int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

    void union_(int a, int b) {
        int ra = find(a), rb = find(b);
        if (ra == rb) return;
        if (size[ra] < size[rb]) {
            int t = ra;
            ra = rb;
            rb = t;
        }
        parent[rb] = ra;
        size[ra] += size[rb];
    }
};
""",
            trace=r"""
function run(n, edges, s, d) {
  const parent = [...Array(n).keys()], find = x => { while (parent[x] !== x) x = parent[x]; return x; };
  const nodes = parent.map(i => ({ id: i })), colour = () => { const roots = [...new Set(parent.map((_, i) => find(i)))]; return Object.fromEntries(parent.map((_, i) => [i, ['cur', 'alt', 'ok', 'bad', 'sel'][roots.indexOf(find(i)) % 5]])); };
  A.step('Every node starts in its own set.', A.graph('graph', nodes, []), A.arr('parent', parent));
  edges.forEach(([a, b], i) => { const ra = find(a), rb = find(b); if (ra !== rb) parent[rb] = ra; A.step(ra === rb ? `Edge ${a}–${b}: already in the same set.` : `Edge ${a}–${b}: merge their sets.`, A.graph('graph', nodes, edges.slice(0, i + 1), { hl: colour() }), A.arr('parent', parent)); });
  const ok = find(s) === find(d);
  A.step(`${s} has root ${find(s)}, ${d} has root ${find(d)}: ${ok ? 'same set, so a path exists' : 'different sets, so no path'}.`, A.graph('graph', nodes, edges, { hl: { [s]: ok ? 'ok' : 'bad', [d]: ok ? 'ok' : 'bad' } }), A.text('Result', String(ok), ok ? 'ok' : 'bad'));
}
A.scenario('Two components', '0 → 5', () => run(6, [[0, 1], [0, 2], [3, 5], [5, 4], [4, 3]], 0, 5));
A.scenario('Triangle', '0 → 2', () => run(3, [[0, 1], [1, 2], [2, 0]], 0, 2));
""",
        ),
    ],
)
