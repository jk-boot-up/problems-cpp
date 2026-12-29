"""547. Number of Provinces"""

PROBLEM = dict(
    num=547,
    slug='number-of-provinces',
    title='Number of Provinces',
    diff='Medium',
    topic='Graph General',
    spec=r"""
`isConnected[i][j] = 1` means cities `i` and `j` are directly connected. A province is a group of directly or indirectly connected cities.
Return the number of provinces.

**Example**
```
[[1,1,0],[1,1,0],[0,0,1]] → 2,   [[1,0,0],[0,1,0],[0,0,1]] → 3
```

**Constraints**
* `1 <= n <= 200`
""",
    test=r"""
static NumberOfProvinces solution;

TEST(examples) {
    expectEqual(2, solution.findCircleNum({{1, 1, 0}, {1, 1, 0}, {0, 0, 1}}));
    expectEqual(3, solution.findCircleNum({{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}));
}
""",
    versions=[
        dict(
            name='Depth-first search',
            idea='Start at an unvisited city and visit everything connected with it.',
            approach=r"""
**Count the starts.** Each search marks one whole province. The number of searches that begin at an unvisited city is the answer.

* Time: **O(n²)** — the row of each city is read once.
* Space: **O(n)** — marks and recursion depth.
""",
            code=r"""
class NumberOfProvinces {
public:
    int findCircleNum(const std::vector<std::vector<int>>& isConnected) {
        std::vector<bool> seen(isConnected.size());
        int provinces = 0;
        for (int city = 0; city < std::ssize(seen); ++city) {
            if (seen[city]) continue;
            ++provinces;
            visit(isConnected, city, seen);
        }
        return provinces;
    }

private:
    void visit(const std::vector<std::vector<int>>& isConnected, int city, std::vector<bool>& seen) {
        seen[city] = true;
        for (int next = 0; next < std::ssize(seen); ++next)
            if (isConnected[city][next] == 1 && !seen[next]) visit(isConnected, next, seen);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(M) {
  const n = M.length, C = {}, N = M.map((_, i) => ({ id: i, label: String(i) })), E = [], K = ['ok', 'alt', 'sel', 'bad']; M.forEach((r, i) => r.forEach((x, j) => x && i < j && E.push([i, j]))); let p = 0; const V = (h, r) => [A.graph('cities', N, E, { hl: { ...C, ...h } }), A.grid('isConnected', M, { hl: r >= 0 ? Object.fromEntries(M.map((_, j) => [`${r},${j}`, 'sel'])) : {} }), A.vars({ provinces: p })]; A.step('No city is visited.', V({}, -1)); const f = i => { C[i] = K[(p - 1) % 4]; A.step(`Visit city ${i} and read its row.`, V({ [i]: 'cur' }, i)); for (let j = 0; j < n; j++) if (M[i][j] && !(j in C)) f(j); }; for (let i = 0; i < n; i++) if (!(i in C)) { p++; A.step(`City ${i} is new: province ${p}.`, V({ [i]: 'cur' }, -1)); f(i); } A.step(`${p} provinces.`, A.text('Result', p, 'ok'));
}
A.scenario('Two provinces', 'five cities', () => run([[1, 1, 0, 0, 0], [1, 1, 0, 0, 1], [0, 0, 1, 1, 0], [0, 0, 1, 1, 0], [0, 1, 0, 0, 1]]));
""",
        ),
        dict(
            name='Union-find',
            idea='Count connected components with union-find: every successful union merges two provinces.',
            approach=r"""
**Disjoint sets.** Start with `n` provinces; for each connected pair `(i, j)` with `j > i`, a union of two different roots reduces the count.

* Time: **O(n²·α(n))** — every matrix cell is examined.
* Space: **O(n)** — the parent array.
""",
            code=r"""
class NumberOfProvinces {
    std::vector<int> parent;

    int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }

public:
    int findCircleNum(const std::vector<std::vector<int>>& isConnected) {
        int n = std::ssize(isConnected), provinces = n;
        parent = std::vector<int>(n);
        for (int i = 0; i < n; ++i) parent[i] = i;
        for (int i = 0; i < n; ++i) {
            for (int j = i + 1; j < n; ++j) {
                if (isConnected[i][j] == 1) {
                    int a = find(i), b = find(j);
                    if (a != b) {
                        parent[a] = b;
                        --provinces;
                    }
                }
            }
        }
        return provinces;
    }
};
""",
            trace=r"""
function run(m) {
  const n = m.length, par = [...Array(n).keys()], find = x => (par[x] === x ? x : (par[x] = find(par[x])));
  const nodes = [...Array(n)].map((_, i) => ({ id: i, label: i })), edges = [];
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) if (m[i][j]) edges.push([i, j]);
  let count = n; const hues = ['ok', 'sel', 'alt', 'cur'];
  const color = () => { const roots = [...new Set(nodes.map(x => find(x.id)))]; return Object.fromEntries(nodes.map(x => [x.id, hues[roots.indexOf(find(x.id)) % 4]])); };
  A.step(`Start with ${n} provinces, one per city.`, A.graph('cities', nodes, edges, { hl: color() }), A.vars({ provinces: count }));
  for (const [i, j] of edges) { const a = find(i), b = find(j); if (a !== b) { par[a] = b; count--; } A.step(a !== b ? `Cities ${i} and ${j} are connected: merge their provinces. ${count} left.` : `Cities ${i} and ${j} are already in the same province.`, A.graph('cities', nodes, edges.map(e => [...e, '', e[0] === i && e[1] === j ? 'cur' : '']), { hl: color() }), A.vars({ provinces: count })); }
  A.step(`${count} provinces.`, A.text('Result', count, 'ok'));
}
A.scenario('Two provinces', '[[1,1,0,0],[1,1,0,0],[0,0,1,1],[0,0,1,1]]', () => run([[1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 1], [0, 0, 1, 1]]));
""",
        ),
    ],
)
