"""1857. Largest Color Value in a Directed Graph"""

PROBLEM = dict(
    num=1857,
    slug='largest-color-value-in-a-directed-graph',
    title='Largest Color Value in a Directed Graph',
    diff='Hard',
    topic='Graph General',
    spec=r"""
Each node of a directed graph has a color (a letter). The value of a path is the count of its most frequent color. Return the largest value of any path, or `-1` if the graph contains a cycle.

**Example**
```
"abaca", [[0,1],[0,2],[2,3],[3,4]] → 3   (0 → 2 → 3 → 4 has three a)
"a", [[0,0]]                       → -1
```

**Constraints**
* up to `10^5` nodes and edges
""",
    test=r"""
static LargestColorValue solution;

TEST(examples) {
    expectEqual(3, solution.largestPathValue("abaca", {{0, 1}, {0, 2}, {2, 3}, {3, 4}}));
    expectEqual(-1, solution.largestPathValue("a", {{0, 0}}));
    expectEqual(1, solution.largestPathValue("abc", {}));
    expectEqual(2, solution.largestPathValue("aabb", {{0, 2}, {1, 2}, {2, 3}}));
    expectEqual(-1, solution.largestPathValue("aaaa", {{0, 1}, {1, 2}, {2, 1}, {2, 3}}));
}
""",
    versions=[
        dict(
            name='Depth-first search with memory',
            idea='The counters of a node follow from those of its successors.',
            approach=r"""
**Three states.** A node is new, on the current path, or finished. Meeting a node on the current path again means a cycle. A finished node keeps the largest count of each color on any path that starts there.

* Time: **O(26 · (n + m))** — each edge once.
* Space: **O(26 · n + m)** — counters, lists and up to `n` recursive calls (very deep graphs may need a larger stack).
""",
            code=r"""
class LargestColorValue {
    std::vector<std::vector<int>> next;
    std::vector<std::vector<int>> count;
    std::vector<int> state;  // 0 new, 1 on the path, 2 finished

public:
    int largestPathValue(const std::string& colors, const std::vector<std::vector<int>>& edges) {
        int n = std::ssize(colors), best = 0;
        next = {};
        for (int i = 0; i < n; ++i) next.emplace_back();
        for (const std::vector<int>& e : edges) next[e[0]].push_back(e[1]);
        count = std::vector<std::vector<int>>(n, std::vector<int>(26));
        state = std::vector<int>(n);
        for (int u = 0; u < n; ++u) {
            if (!visit(u, colors)) return -1;
            for (int c : count[u]) best = std::max(best, c);
        }
        return best;
    }

private:
    bool visit(int u, const std::string& colors) {
        if (state[u] > 0) return state[u] == 2;
        state[u] = 1;
        for (int v : next[u]) {
            if (!visit(v, colors)) return false;
            for (int c = 0; c < 26; ++c) count[u][c] = std::max(count[u][c], count[v][c]);
        }
        ++count[u][colors[u] - 'a'];
        state[u] = 2;
        return true;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s, E, P) {
  const n = s.length, K = [...new Set(s)].sort(), C = [...s].map(() => K.map(() => 0)), S = {}; const G = h => A.graph('graph', [...s].map((c, i) => ({ id: i, label: `${i}: ${c}`, x: P[i][0], y: P[i][1] })), E, { directed: true, hl: { ...S, ...h } }), T = () => A.grid(`counts of ${K.join(', ')} per node`, C); A.step('Follow the edges as deep as possible.', G({})); const f = u => { if (S[u]) { if (S[u] === 'sel') A.step(`Node ${u} is already on the current path: cycle.`, G({ [u]: 'bad' })); return S[u] === 'ok'; } S[u] = 'sel'; A.step(`Enter node ${u}.`, G({ [u]: 'cur' }), T()); for (const [a, v] of E) { if (a !== u) continue; if (!f(v)) return false; K.forEach((_, c) => (C[u][c] = Math.max(C[u][c], C[v][c]))); } C[u][K.indexOf(s[u])]++; S[u] = 'ok'; A.step(`Node ${u} is finished: ${K.map((c, k) => `${C[u][k]} ${c}`).join(', ')}.`, G({}), T()); return true; }; for (let u = 0; u < n; u++) if (!f(u)) { A.step('No value exists.', A.text('Result', -1, 'bad')); return; } const b = Math.max(...C.flat()); A.step(`Best value ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two ways from the start', '"abaca"', () => run('abaca', [[0, 1], [0, 2], [2, 3], [3, 4]], [[40, 90], [140, 30], [140, 150], [240, 150], [340, 150]]));
A.scenario('A cycle', '"abaa"', () => run('abaa', [[0, 1], [1, 2], [2, 3], [3, 1]], [[40, 90], [140, 90], [240, 30], [240, 150]]));
""",
        ),
        dict(
            name='Topological order with 26 counters',
            idea='For each node and color, keep the largest count on any path that ends there.',
            approach=r"""
**Kahn's algorithm with DP.** Process a node only when all its predecessors are done. Then its counters are final: add its own color and pass the maximum of each color to all successors. If not all nodes are processed, there is a cycle.

* Time: **O(26 · (n + m))** — 26 counters per edge.
* Space: **O(26 · n + m)** — counters and adjacency lists.
""",
            code=r"""
class LargestColorValue {
public:
    int largestPathValue(const std::string& colors, const std::vector<std::vector<int>>& edges) {
        int n = std::ssize(colors), done = 0, best = 0;
        std::vector<std::vector<int>> next(n);
        std::vector<int> open(n);
        for (const std::vector<int>& e : edges) {
            next[e[0]].push_back(e[1]);
            ++open[e[1]];
        }
        std::vector<std::vector<int>> count(n, std::vector<int>(26));
        std::queue<int> queue;
        for (int i = 0; i < n; ++i)
            if (open[i] == 0) queue.push(i);
        while (!queue.empty()) {
            int u = queue.front();
            queue.pop();
            ++done;
            best = std::max(best, ++count[u][colors[u] - 'a']);
            for (int v : next[u]) {
                for (int c = 0; c < 26; ++c) count[v][c] = std::max(count[v][c], count[u][c]);
                if (--open[v] == 0) queue.push(v);
            }
        }
        return done == n ? best : -1;
    }
};
""",
            trace=r"""
function run(s, E, P) {
  const n = s.length, K = [...new Set(s)].sort(), C = [...s].map(() => K.map(() => 0)), O = [...s].map((_, v) => E.filter(e => e[1] === v).length), q = O.flatMap((x, i) => (x ? [] : [i])), D = {}; let b = 0, d = 0; const G = h => A.graph('graph', [...s].map((c, i) => ({ id: i, label: `${i}: ${c}`, x: P[i][0], y: P[i][1] })), E, { directed: true, hl: { ...D, ...h } }), T = u => A.grid(`counts of ${K.join(', ')} per node`, C, { hl: u < 0 ? {} : Object.fromEntries(K.map((_, k) => [`${u},${k}`, 'cur'])) }); A.step('Nodes without open predecessors can start.', G({}), A.arr('queue', q, { noIdx: true })); while (q.length) { const u = q.shift(); d++; const k = K.indexOf(s[u]); C[u][k]++; b = Math.max(b, C[u][k]); const N = E.filter(e => e[0] === u).map(e => e[1]); for (const v of N) { K.forEach((_, c) => (C[v][c] = Math.max(C[v][c], C[u][c]))); if (!--O[v]) q.push(v); } A.step(`Node ${u}: add its color ${s[u]}${N.length ? ` and pass the counts to ${N.join(', ')}` : ''}.`, G({ [u]: 'cur' }), T(u), A.arr('queue', q, { noIdx: true }), A.vars({ best: b })); D[u] = 'ok'; } A.step(d === n ? `All nodes are done. Best value ${b}.` : 'The other nodes wait for each other: there is a cycle.', G({}), T(-1)); A.step('Finished.', A.text('Result', d === n ? b : -1, d === n ? 'ok' : 'bad'));
}
A.scenario('Two ways from the start', '"abaca"', () => run('abaca', [[0, 1], [0, 2], [2, 3], [3, 4]], [[40, 90], [140, 30], [140, 150], [240, 150], [340, 150]]));
A.scenario('A cycle', '"abaa"', () => run('abaa', [[0, 1], [1, 2], [2, 3], [3, 1]], [[40, 90], [140, 90], [240, 30], [240, 150]]));
""",
        ),
    ],
)
