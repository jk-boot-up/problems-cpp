"""2603. Collect Coins in a Tree"""

PROBLEM = dict(
    num=2603,
    slug='collect-coins-in-a-tree',
    title='Collect Coins in a Tree',
    diff='Hard',
    topic='Graph',
    spec=r"""
In a tree, node `i` has a coin if `coins[i] == 1`. Starting at any node, you can collect all coins within distance 2 of where you stand, or move along an edge. Return the fewest edges you must walk
(repeats count) to collect every coin and return to the start.

**Example**
```
coins = [1,0,0,0,0,1], edges = 0-1-2-3-4-5                              → 2
coins = [0,0,0,1,1,0,0,1], edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[5,6],[5,7]] → 2
```

**Constraints**
* `1 <= n <= 3 * 10^4`
""",
    test=r"""
static CollectCoinsInTree solution;

TEST(examples) {
    expectEqual(2, solution.collectTheCoins({1, 0, 0, 0, 0, 1}, {{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}}));
    expectEqual(2, solution.collectTheCoins({0, 0, 0, 1, 1, 0, 0, 1},
                                            {{0, 1}, {0, 2}, {1, 3}, {1, 4}, {2, 5}, {5, 6}, {5, 7}}));
    expectEqual(0, solution.collectTheCoins({0}, {}));
    expectEqual(0, solution.collectTheCoins({1, 1, 1}, {{0, 1}, {1, 2}}));
    expectEqual(0, solution.collectTheCoins({0, 0, 0}, {{0, 1}, {1, 2}}));
    expectEqual(4, solution.collectTheCoins({1, 0, 0, 0, 0, 0, 1}, {{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}, {5, 6}}));
}
""",
    versions=[
        dict(
            name='Try every start',
            idea='Root the tree at every node, count the edges that must be walked, and take the cheapest root.',
            approach=r"""
**Depth decides.** Root the tree at each start. An edge to a child must be walked exactly if the child's subtree contains a coin at depth 2 or more below the child, because coins closer than that can be
collected from the parent's side. Count those edges twice and take the minimum over all roots.

* Time: **O(n²)** — one traversal per root.
* Space: **O(n)** — recursion and adjacency.
""",
            code=r"""
class CollectCoinsInTree {
    std::vector<std::vector<int>> adj;
    std::vector<int> coins;
    int walked = 0;

public:
    int collectTheCoins(const std::vector<int>& coins, const std::vector<std::vector<int>>& edges) {
        this->coins = coins;
        adj = {};
        for (int i = 0; i < std::ssize(coins); ++i) adj.emplace_back();
        for (const std::vector<int>& e : edges) {
            adj[e[0]].push_back(e[1]);
            adj[e[1]].push_back(e[0]);
        }
        int best = INT_MAX;
        for (int root = 0; root < std::ssize(coins); ++root) {
            walked = 0;
            deepestCoin(root, -1);
            best = std::min(best, 2 * walked);
        }
        return best;
    }

private:
    /** Depth of the deepest coin below x (0 = x itself), or -1; counts the edges that must be walked. */
    int deepestCoin(int x, int parent) {
        int deepest = coins[x] == 1 ? 0 : -1;
        for (int y : adj[x]) {
            if (y == parent) continue;
            int d = deepestCoin(y, x);
            if (d >= 2) ++walked;
            if (d >= 0) deepest = std::max(deepest, d + 1);
        }
        return deepest;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(coins, ed) {
  const nodes = coins.map((c, i) => ({ id: i, label: c ? `${i} ●` : i })); let best = Infinity; A.step('Try each node as the start.', A.graph('tree (● = coin)', nodes, ed));
  coins.forEach((_, r) => { const w = []; (function f(x, p) { let m = coins[x] ? 0 : -1; ed.forEach(([a, b]) => { const y = a === x ? b : b === x ? a : -1; if (y < 0 || y === p) return; const d = f(y, x); if (d >= 2) w.push([x, y]); if (d >= 0) m = Math.max(m, d + 1); }); return m; })(r, -1); best = Math.min(best, 2 * w.length); A.step(`Start at ${r}: ${w.length ? `walk ${w.map(e => e.join('→')).join(', ')}` : 'no walking'}, cost ${2 * w.length}.`, A.graph('tree (● = coin)', nodes, ed, { hl: { ...Object.fromEntries(w.flat().map(x => [x, 'sel'])), [r]: 'cur' } }), A.vars({ best })); });
  A.step(`Cheapest: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('A path', 'coins at both ends', () => run([1, 0, 0, 0, 0, 1], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]]));
""",
        ),
        dict(
            name='Trim leaves twice',
            idea='Cut away useless branches, then the outer two layers; every edge that is left is walked twice.',
            approach=r"""
**Peel the tree.** Leaves without a coin never need a visit, so remove them again and again. Now every leaf has a coin, and it can be picked up from two steps away: remove two more layers of
leaves. What remains must be walked completely, there and back, so the answer is twice the number of remaining edges.

* Time: **O(n)** — each node and edge is removed once.
* Space: **O(n)** — adjacency and degrees.
""",
            code=r"""
class CollectCoinsInTree {
public:
    int collectTheCoins(const std::vector<int>& coins, const std::vector<std::vector<int>>& edges) {
        int n = std::ssize(coins), left = n - 1;
        std::vector<std::vector<int>> adj(n);
        std::vector<int> degree(n);
        for (const std::vector<int>& e : edges) {
            adj[e[0]].push_back(e[1]);
            adj[e[1]].push_back(e[0]);
            ++degree[e[0]];
            ++degree[e[1]];
        }
        std::queue<int> leaves;
        for (int i = 0; i < n; ++i)
            if (degree[i] == 1 && coins[i] == 0) leaves.push(i);
        while (!leaves.empty()) {
            // branches without coins
            int x = leaves.front();
            leaves.pop();
            if (degree[x] == 0) continue;
            degree[x] = 0;
            --left;
            for (int y : adj[x])
                if (degree[y] > 0 && --degree[y] == 1 && coins[y] == 0) leaves.push(y);
        }
        for (int round = 0; round < 2; ++round) {
            // coins can be reached from two steps away
            std::vector<int> layer;
            for (int i = 0; i < n; ++i)
                if (degree[i] == 1) layer.push_back(i);
            for (int x : layer) {
                if (degree[x] == 0) continue;
                degree[x] = 0;
                --left;
                for (int y : adj[x])
                    if (degree[y] > 0) --degree[y];
            }
        }
        return std::max(0, left) * 2;
    }
};
""",
            trace=r"""
function run(coins, ed) {
  const nodes = coins.map((c, i) => ({ id: i, label: c ? `${i} ●` : i })), gone = new Set(); let E = ed.slice(); const deg = x => E.filter(e => e.includes(x)).length, V = hl => A.graph('tree (● = coin)', nodes.filter(n => !gone.has(n.id)), E, { hl });
  A.step('Coins can be collected from two edges away.', V({}));
  for (; ;) { const l = nodes.map(n => n.id).filter(x => !gone.has(x) && !coins[x] && deg(x) <= 1 && gone.size < nodes.length - 1); if (!l.length) break; A.step(`Leaves without a coin (${l.join(', ')}) are never needed. Remove them.`, V(Object.fromEntries(l.map(x => [x, 'bad'])))); l.forEach(x => gone.add(x)); E = E.filter(e => !gone.has(e[0]) && !gone.has(e[1])); }
  for (let r = 1; r <= 2; r++) { const l = nodes.map(n => n.id).filter(x => !gone.has(x) && deg(x) <= 1); A.step(`Trim layer ${r}: ${l.join(', ') || 'nothing left'} can be served from further inside.`, V(Object.fromEntries(l.map(x => [x, 'alt'])))); if (gone.size + l.length >= nodes.length) { E = []; break; } l.forEach(x => gone.add(x)); E = E.filter(e => !gone.has(e[0]) && !gone.has(e[1])); }
  A.step(`${E.length} edge${E.length === 1 ? '' : 's'} left to walk, there and back.`, V(Object.fromEntries(E.flat().map(x => [x, 'ok'])))); A.step(`Answer: ${2 * E.length}.`, A.text('Result', 2 * E.length, 'ok'));
}
A.scenario('A path', 'coins at both ends', () => run([1, 0, 0, 0, 0, 1], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]]));
A.scenario('Branches', '8 nodes', () => run([0, 0, 0, 1, 1, 0, 0, 1], [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [5, 6], [5, 7]]));
""",
        ),
    ],
)
