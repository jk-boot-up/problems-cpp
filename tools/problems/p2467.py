"""2467. Most Profitable Path in a Tree"""

PROBLEM = dict(
    num=2467,
    slug='most-profitable-path-in-a-tree',
    title='Most Profitable Path in a Tree',
    diff='Medium',
    topic='Tree',
    spec=r"""
Alice starts at node 0 and goes to some leaf, Bob starts at `bob` and goes to node 0, one edge per second each. Whoever opens the gate of a node first gets `amount` (or pays it, if negative); if both arrive together, they share it. Return Alice's highest possible income.

**Example**
```
edges = [[0,1],[1,2],[1,3],[3,4]], bob = 3, amount = [-2,4,2,-4,6] → 6
edges = [[0,1]], bob = 1, amount = [-7280,2350]                    → -7280
```

**Constraints**
* `2 <= n <= 10^5`, all amounts are even
""",
    test=r"""
static MostProfitablePath solution;

TEST(examples) {
    expectEqual(6, solution.mostProfitablePath({{0, 1}, {1, 2}, {1, 3}, {3, 4}}, 3, {-2, 4, 2, -4, 6}));
    expectEqual(-7280, solution.mostProfitablePath({{0, 1}}, 1, {-7280, 2350}));
    expectEqual(14, solution.mostProfitablePath({{0, 1}, {1, 2}, {0, 3}}, 2, {4, 20, 6, 2}));
}
""",
    versions=[
        dict(
            name='Follow each leaf upwards',
            idea="Compute Bob's arrival times and add up the way of every leaf separately.",
            approach=r"""
**One path per leaf.** With the parents, the way from a leaf to the root is easy to follow. Common parts near the root are added again for every leaf.

* Time: **O(n · h)** — up to `n` leaves with ways of length `h`.
* Space: **O(n)** — parents, depths and Bob's times.
""",
            code=r"""
class MostProfitablePath {
    std::vector<int> parent;
    std::vector<int> depth;

public:
    int mostProfitablePath(const std::vector<std::vector<int>>& edges, int bob, const std::vector<int>& amount) {
        int n = std::ssize(amount), best = INT_MIN;
        std::vector<std::vector<int>> next(n);
        for (const std::vector<int>& e : edges) {
            next[e[0]].push_back(e[1]);
            next[e[1]].push_back(e[0]);
        }
        parent = std::vector<int>(n);
        depth = std::vector<int>(n);
        explore(next, 0, -1);
        std::vector<int> bobTime(n, n);
        for (int node = bob, t = 0; node >= 0; node = parent[node]) bobTime[node] = t++;
        for (int leaf = 1; leaf < n; ++leaf) {
            if (std::ssize(next[leaf]) > 1) continue;
            int income = 0;
            for (int node = leaf; node >= 0; node = parent[node]) {
                if (depth[node] < bobTime[node]) income += amount[node];
                else if (depth[node] == bobTime[node]) income += amount[node] / 2;
            }
            best = std::max(best, income);
        }
        return best;
    }

private:
    void explore(const std::vector<std::vector<int>>& next, int node, int from) {
        parent[node] = from;
        if (from >= 0) depth[node] = depth[from] + 1;
        for (int to : next[node])
            if (to != from) explore(next, to, node);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(P, E, bob, M) {
  const n = P.length, p = [-1], d = [0], o = [0]; for (const u of o) for (const [a, b] of E) { const v = a === u ? b : b === u ? a : -1; if (v >= 0 && v !== p[u]) { p[v] = u; d[v] = d[u] + 1; o.push(v); } } const B = P.map(() => '–'); for (let u = bob, t = 0; u >= 0; u = p[u]) B[u] = t++; const N = P.map(([x, y], i) => ({ id: i, label: `${i}: ${M[i]}`, x, y })); A.step('The tree with the amounts.', A.graph('tree', N, E, { hl: { 0: 'ok', [bob]: 'alt' } })); A.step("Alice's and Bob's arrival times.", A.graph('tree', N, E), A.arr('Alice', d), A.arr('Bob', B)); let b = -Infinity; for (let l = 1; l < n; l++) { if (E.filter(e => e.includes(l)).length > 1) continue; let s = 0; const h = {}, t = []; for (let u = l; u >= 0; u = p[u]) { const v = B[u] === '–' || d[u] < B[u] ? M[u] : d[u] === B[u] ? M[u] / 2 : 0; s += v; t.unshift(v); h[u] = 'cur'; } b = Math.max(b, s); A.step(`Leaf ${l}: ${t.map(x => (x < 0 ? `(${x})` : x)).join(' + ')} = ${s}.`, A.graph('tree', N, E, { hl: h }), A.vars({ best: b })); } A.step(`Highest income: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Meeting on the way', 'bob = 3', () => run([[60, 40], [160, 90], [80, 180], [260, 140], [340, 210]], [[0, 1], [1, 2], [1, 3], [3, 4]], 3, [-2, 4, 2, -4, 6]));
""",
        ),
        dict(
            name="Change Bob's nodes first",
            idea="Bob's way is fixed; after adjusting the amounts on it, Alice looks for the best leaf.",
            approach=r"""
**Compare times.** Alice reaches a node after `depth` seconds. On Bob's way up, a node he reaches earlier is worth 0 for her, at the same time half, and later nothing changes. After that, go through the nodes from the root down, add the income of the parent, and take the best leaf.

* Time: **O(n)** — one search, Bob's way and one pass.
* Space: **O(n)** — adjacency lists and arrays.
""",
            code=r"""
class MostProfitablePath {
public:
    int mostProfitablePath(const std::vector<std::vector<int>>& edges, int bob, const std::vector<int>& amount) {
        int n = std::ssize(amount);
        std::vector<std::vector<int>> next(n);
        for (const std::vector<int>& e : edges) {
            next[e[0]].push_back(e[1]);
            next[e[1]].push_back(e[0]);
        }
        std::vector<int> parent(n);
        std::vector<int> depth(n);
        std::vector<int> order(n);
        std::vector<int> income = amount;
        parent[0] = -1;
        for (int i = 0, found = 1; i < n; ++i) {
            for (int to : next[order[i]]) {
                if (to == parent[order[i]]) continue;
                parent[to] = order[i];
                depth[to] = depth[order[i]] + 1;
                order[found++] = to;
            }
        }
        for (int node = bob, time = 0; time <= depth[node]; node = parent[node], ++time) {
            income[node] = time < depth[node] ? 0 : income[node] / 2;
            if (node == 0) break;
        }
        int best = INT_MIN;
        for (int node : order) {
            if (node == 0) continue;
            income[node] += income[parent[node]];
            if (std::ssize(next[node]) == 1) best = std::max(best, income[node]);
        }
        return best;
    }
};
""",
            trace=r"""
function run(P, E, bob, M) {
  const n = P.length, p = [-1], d = [0], o = [0]; for (const u of o) for (const [a, b] of E) { const v = a === u ? b : b === u ? a : -1; if (v >= 0 && v !== p[u]) { p[v] = u; d[v] = d[u] + 1; o.push(v); } } const I = M.slice(), N = () => P.map(([x, y], i) => ({ id: i, label: `${i}: ${I[i]}`, x, y })), V = h => A.graph('node: value for Alice', N(), E, { hl: h }); A.step(`Alice starts at 0, Bob at ${bob}.`, V({ 0: 'ok', [bob]: 'alt' })); for (let u = bob, t = 0; ; u = p[u], t++) { if (t > d[u]) { A.step(`Bob reaches ${u} after ${t} second${t === 1 ? '' : 's'}, later than Alice. From here on, nothing changes.`, V({ [u]: 'alt' })); break; } if (t < d[u]) { I[u] = 0; A.step(`Bob is at ${u} after ${t} second${t === 1 ? '' : 's'}, Alice would need ${d[u]}: nothing left for her.`, V({ [u]: 'alt' })); } else { I[u] /= 2; A.step(`Both reach ${u} after ${t} second${t === 1 ? '' : 's'}: half for each.`, V({ [u]: 'cur' })); } if (!u) break; } let b = -Infinity, w = -1; for (const u of o) { if (!u) continue; I[u] += I[p[u]]; const l = E.filter(e => e.includes(u)).length === 1; if (l && I[u] > b) { b = I[u]; w = u; } A.step(`Income up to ${u}: ${I[u]}${l ? ' at a leaf' : ''}.`, V({ [u]: l ? 'ok' : 'cur', [p[u]]: 'sel' }), A.vars({ best: b === -Infinity ? '–' : b })); } A.step(`Alice goes to leaf ${w}: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Meeting on the way', 'bob = 3', () => run([[60, 40], [160, 90], [80, 180], [260, 140], [340, 210]], [[0, 1], [1, 2], [1, 3], [3, 4]], 3, [-2, 4, 2, -4, 6]));
A.scenario('Longer way for Bob', 'bob = 4', () => run([[190, 30], [100, 90], [280, 90], [60, 170], [140, 170], [280, 170]], [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5]], 4, [2, 10, -6, 4, 8, 12]));
""",
        ),
    ],
)
