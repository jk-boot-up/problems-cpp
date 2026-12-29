"""834. Sum of Distances in Tree"""

PROBLEM = dict(
    num=834,
    slug='sum-of-distances-in-tree',
    title='Sum of Distances in Tree',
    diff='Hard',
    topic='Tree',
    spec=r"""
A tree has `n` nodes. Return for every node the sum of its distances to all others.

**Example**
```
n = 6, edges = [[0,1],[0,2],[2,3],[2,4],[2,5]] → [8,12,6,10,10,10]
```

**Constraints**
* `1 <= n <= 3 * 10^4`
""",
    test=r"""
static SumOfDistances solution;

TEST(examples) {
    expectEqual({8, 12, 6, 10, 10, 10}, solution.sumOfDistancesInTree(6, {{0, 1}, {0, 2}, {2, 3}, {2, 4}, {2, 5}}));
    expectEqual({0}, solution.sumOfDistancesInTree(1, {}));
    expectEqual({1, 1}, solution.sumOfDistancesInTree(2, {{1, 0}}));
    expectEqual({4, 4, 6, 6}, solution.sumOfDistancesInTree(4, {{0, 1}, {1, 2}, {0, 3}}));
}
""",
    versions=[
        dict(
            name='Search from every node',
            idea='Run a breadth-first search from each node and add up the levels.',
            approach=r"""
**Direct solution.** One search gives all distances from its start.

* Time: **O(n²)** — `n` searches.
* Space: **O(n)** — adjacency lists, queue and distances.
""",
            code=r"""
class SumOfDistances {
public:
    std::vector<int> sumOfDistancesInTree(int n, const std::vector<std::vector<int>>& edges) {
        std::vector<std::vector<int>> next(n);
        for (const std::vector<int>& e : edges) {
            next[e[0]].push_back(e[1]);
            next[e[1]].push_back(e[0]);
        }
        std::vector<int> answer(n);
        for (int start = 0; start < n; ++start) {
            std::vector<int> distance(n, -1);
            distance[start] = 0;
            std::queue<int> queue;
            queue.push(start);
            while (!queue.empty()) {
                int node = queue.front();
                queue.pop();
                answer[start] += distance[node];
                for (int to : next[node]) {
                    if (distance[to] >= 0) continue;
                    distance[to] = distance[node] + 1;
                    queue.push(to);
                }
            }
        }
        return answer;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n, E, P) {
  const X = P.map((_, i) => E.filter(e => e.includes(i)).map(e => (e[0] === i ? e[1] : e[0]))), r = new Array(n).fill(''); A.step('Search from every node.', A.graph('tree', P.map(([x, y], i) => ({ id: i, label: i, x, y })), E)); for (let s = 0; s < n; s++) { const d = new Array(n).fill(-1), q = [s]; d[s] = 0; for (const v of q) for (const w of X[v]) if (d[w] < 0) { d[w] = d[v] + 1; q.push(w); } r[s] = d.reduce((a, b) => a + b); A.step(`From ${s}: ${d.filter((_, i) => i !== s).join(' + ')} = ${r[s]}.`, A.graph('tree with distances', P.map(([x, y], i) => ({ id: i, label: `${i}: ${d[i]}`, x, y })), E, { hl: { [s]: 'cur' } }), A.arr('sum of distances', r, { hl: { [s]: 'ok' } })); } A.step('All sums are known.', A.arr('Result', r));
}
A.scenario('Six nodes', 'two levels', () => run(6, [[0, 1], [0, 2], [2, 3], [2, 4], [2, 5]], [[150, 30], [70, 110], [230, 110], [150, 200], [230, 200], [310, 200]]));
""",
        ),
        dict(
            name='Move the root',
            idea="Stepping from a parent to its child brings the child's subtree closer and everything else further away.",
            approach=r"""
**Two passes.** Find an order in which parents come before children. Backwards, compute the size of each subtree and the sum of distances for the root. Forwards: from the parent to a child with subtree size `s`, `s` nodes get closer by 1 and `n - s` further away, so `answer[child] = answer[parent] + n - 2 · s`.

* Time: **O(n)** — one search and two passes.
* Space: **O(n)** — adjacency lists and arrays.
""",
            code=r"""
class SumOfDistances {
public:
    std::vector<int> sumOfDistancesInTree(int n, const std::vector<std::vector<int>>& edges) {
        std::vector<std::vector<int>> next(n);
        for (const std::vector<int>& e : edges) {
            next[e[0]].push_back(e[1]);
            next[e[1]].push_back(e[0]);
        }
        std::vector<int> parent(n);
        std::vector<int> order(n);
        std::vector<int> size(n);
        std::vector<int> answer(n);
        parent[0] = -1;
        for (int i = 0, found = 1; i < n; ++i) {
            for (int child : next[order[i]]) {
                if (child == parent[order[i]]) continue;
                parent[child] = order[i];
                order[found++] = child;
            }
        }
        std::fill(size.begin(), size.end(), 1);
        for (int i = n - 1; i > 0; --i) {
            size[parent[order[i]]] += size[order[i]];
            answer[0] += size[order[i]];  // each node of this subtree uses the edge to the parent
        }
        for (int i = 1; i < n; ++i) answer[order[i]] = answer[parent[order[i]]] + n - 2 * size[order[i]];
        return answer;
    }
};
""",
            trace=r"""
function run(n, E, P) {
  const N = P.map(([x, y], i) => ({ id: i, label: i, x, y })), X = N.map((_, i) => E.filter(e => e.includes(i)).map(e => (e[0] === i ? e[1] : e[0]))), p = [-1], o = [0]; for (let i = 0; i < n; i++) for (const c of X[o[i]]) if (c !== p[o[i]]) { p[c] = o[i]; o.push(c); } const s = new Array(n).fill(1), r = new Array(n).fill(''); const V = h => [A.graph('tree with root 0', N, E, { hl: h }), A.arr('subtree size', s), A.arr('sum of distances', r)]; A.step('Order the nodes from the root down.', V({ 0: 'cur' }), A.arr('order', o, { noIdx: true })); r[0] = 0; for (let i = n - 1; i > 0; i--) { s[p[o[i]]] += s[o[i]]; r[0] += s[o[i]]; A.step(`Node ${o[i]}: ${s[o[i]]} node${s[o[i]] > 1 ? 's use' : ' uses'} the edge to ${p[o[i]]} on the way from the root.`, V({ [o[i]]: 'cur', [p[o[i]]]: 'alt' })); } for (let i = 1; i < n; i++) { const c = o[i], q = p[c]; r[c] = r[q] + n - 2 * s[c]; A.step(`From ${q} to ${c}: ${s[c]} closer, ${n - s[c]} further away: ${r[q]} + ${n - s[c]} − ${s[c]} = ${r[c]}.`, V({ [c]: 'ok', [q]: 'alt' })); } A.step('All sums are known.', A.arr('Result', r));
}
A.scenario('Six nodes', 'two levels', () => run(6, [[0, 1], [0, 2], [2, 3], [2, 4], [2, 5]], [[150, 30], [70, 110], [230, 110], [150, 200], [230, 200], [310, 200]]));
A.scenario('Path', 'four nodes', () => run(4, [[0, 1], [1, 2], [2, 3]], [[40, 110], [140, 110], [240, 110], [340, 110]]));
""",
        ),
    ],
)
