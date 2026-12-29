"""310. Minimum Height Trees"""

PROBLEM = dict(
    num=310,
    slug='minimum-height-trees',
    title='Minimum Height Trees',
    diff='Medium',
    topic='Graph BFS',
    spec=r"""
A tree with `n` nodes can be rooted at any node. Return all roots that give the smallest height.

**Example**
```
n = 4, [[1,0],[1,2],[1,3]]             → [1]
n = 6, [[3,0],[3,1],[3,2],[3,4],[5,4]] → [3,4]
```

**Constraints**
* `1 <= n <= 2 * 10^4`
""",
    test=r"""
static MinimumHeightTrees solution;

static std::vector<int> solve(int n, const std::vector<std::vector<int>>& edges) {
    std::vector<int> out = solution.findMinHeightTrees(n, edges);
    std::sort(out.begin(), out.end());
    return out;
}

TEST(examples) {
    expectEqual({1}, solve(4, {{1, 0}, {1, 2}, {1, 3}}));
    expectEqual({3, 4}, solve(6, {{3, 0}, {3, 1}, {3, 2}, {3, 4}, {5, 4}}));
    expectEqual({0}, solve(1, {}));
    expectEqual({0, 1}, solve(2, {{0, 1}}));
}
""",
    versions=[
        dict(
            name='Measure every root',
            idea='Compute the height for each node as the root and keep the smallest.',
            approach=r"""
**Brute force.** A depth-first search from every node gives its height.

* Time: **O(n²)** — one search per root.
* Space: **O(n)** — neighbour lists and recursion.
""",
            code=r"""
class MinimumHeightTrees {
    std::vector<std::vector<int>> adj;

public:
    std::vector<int> findMinHeightTrees(int n, const std::vector<std::vector<int>>& edges) {
        adj = {};
        for (int i = 0; i < n; ++i) adj.emplace_back();
        for (const std::vector<int>& e : edges) {
            adj[e[0]].push_back(e[1]);
            adj[e[1]].push_back(e[0]);
        }
        std::vector<int> best;
        int lowest = n;
        for (int i = 0; i < n; ++i) {
            int h = height(i, -1);
            if (h < lowest) {
                lowest = h;
                best.clear();
            }
            if (h == lowest) best.push_back(i);
        }
        return best;
    }

private:
    int height(int x, int parent) {
        int h = 0;
        for (int y : adj[x])
            if (y != parent) h = std::max(h, 1 + height(y, x));
        return h;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n, E, pos) {
  const N = pos.map(([x, y], i) => ({ id: i, x, y })), H = {}; let b = Infinity; const h = (x, p) => Math.max(0, ...E.flatMap(([a, c]) => { const y = a === x ? c : c === x ? a : p; return y !== p && y >= 0 && (a === x || c === x) ? [1 + h(y, x)] : []; })); A.step('Try every node as the root.', A.graph('tree', N, E)); for (let i = 0; i < n; i++) { H[i] = h(i, -1); b = Math.min(b, H[i]); A.step(`Root ${i}: height ${H[i]}.`, A.graph('tree', N, E, { hl: { [i]: H[i] === b ? 'ok' : 'cur' } }), A.map('height', H)); } const r = Object.keys(H).filter(i => H[i] === b); A.step(`Smallest height ${b}: ${r.join(' and ')}.`, A.text('Result', `[${r}]`, 'ok'));
}
A.scenario('Two centres', '6 nodes', () => run(6, [[3, 0], [3, 1], [3, 2], [3, 4], [5, 4]], [[60, 40], [60, 120], [60, 200], [180, 120], [290, 120], [400, 120]]));
""",
        ),
        dict(
            name='Peel leaves to the centre',
            idea='Remove all leaves layer by layer; the last one or two nodes are the middle of the longest path.',
            approach=r"""
**The centre of the tree.** The best root lies in the middle of the longest path, so there are one or two. Removing all current leaves shortens this path by one at both ends. Repeat until at most two nodes remain.

* Time: **O(n)** — each node is removed once.
* Space: **O(n)** — neighbour lists and degrees.
""",
            code=r"""
class MinimumHeightTrees {
public:
    std::vector<int> findMinHeightTrees(int n, const std::vector<std::vector<int>>& edges) {
        std::vector<std::vector<int>> adj(n);
        std::vector<int> degree(n);
        for (const std::vector<int>& e : edges) {
            adj[e[0]].push_back(e[1]);
            adj[e[1]].push_back(e[0]);
            ++degree[e[0]];
            ++degree[e[1]];
        }
        std::vector<int> leaves;
        for (int i = 0; i < n; ++i)
            if (degree[i] <= 1) leaves.push_back(i);
        for (int left = n; left > 2;) {
            left -= std::ssize(leaves);
            std::vector<int> next;
            for (int x : leaves)
                for (int y : adj[x])
                    if (--degree[y] == 1) next.push_back(y);
            leaves = std::move(next);
        }
        return leaves;
    }
};
""",
            trace=r"""
function run(n, E, pos) {
  const N = pos.map(([x, y], i) => ({ id: i, x, y })); let L = N, e = E; A.step('Look for the middle of the tree.', A.graph('tree', L, e)); while (L.length > 2) { const lv = L.map(x => x.id).filter(i => e.filter(q => q.includes(i)).length <= 1); A.step(`Leaves ${lv.join(', ')} are never better than their neighbours: remove them.`, A.graph('tree', L, e, { hl: Object.fromEntries(lv.map(i => [i, 'bad'])) })); L = L.filter(x => !lv.includes(x.id)); e = e.filter(q => !lv.includes(q[0]) && !lv.includes(q[1])); A.step(`${L.length} node${L.length > 1 ? 's' : ''} left.`, A.graph('tree', L, e)); } A.step(`Best root${L.length > 1 ? 's' : ''}: ${L.map(x => x.id).join(' and ')}.`, A.graph('tree', N, E, { hl: Object.fromEntries(L.map(x => [x.id, 'ok'])) }), A.text('Result', `[${L.map(x => x.id)}]`, 'ok'));
}
A.scenario('Two centres', '6 nodes', () => run(6, [[3, 0], [3, 1], [3, 2], [3, 4], [5, 4]], [[60, 40], [60, 120], [60, 200], [180, 120], [290, 120], [400, 120]]));
A.scenario('A long path', '7 nodes', () => run(7, [[0, 1], [1, 2], [2, 3], [3, 4], [2, 5], [5, 6]], [[40, 80], [120, 80], [200, 80], [280, 80], [360, 80], [200, 160], [280, 200]]));
""",
        ),
    ],
)
