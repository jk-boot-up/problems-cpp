"""1514. Path with Maximum Probability"""

PROBLEM = dict(
    num=1514,
    slug='path-with-maximum-probability',
    title='Path with Maximum Probability',
    diff='Medium',
    topic='Shortest Path',
    spec=r"""
An undirected graph has `n` nodes; edge `edges[i]` succeeds with probability `succProb[i]`. Return the highest probability of a path from
`start` to `end` (the product of its edges), or 0 if there is none.

**Example**
```
n = 3, edges = [[0,1],[1,2],[0,2]], succProb = [0.5,0.5,0.2], start = 0, end = 2 → 0.25
n = 3, edges = [[0,1],[1,2],[0,2]], succProb = [0.5,0.5,0.3], start = 0, end = 2 → 0.3
```

**Constraints**
* `2 <= n <= 10^4`, up to `2 * 10^4` edges, `0 <= succProb[i] <= 1`
""",
    test=r"""
static MaxProbabilityPath solution;

TEST(examples) {
    std::vector<std::vector<int>> e = {{0, 1}, {1, 2}, {0, 2}};
    expectNear(0.25, solution.maxProbability(3, e, {0.5, 0.5, 0.2}, 0, 2), 1e-9);
    expectNear(0.3, solution.maxProbability(3, e, {0.5, 0.5, 0.3}, 0, 2), 1e-9);
    expectNear(0.0, solution.maxProbability(3, {{0, 1}}, {0.5}, 0, 2), 1e-9);
    expectNear(0.72, solution.maxProbability(4, {{0, 1}, {1, 3}, {0, 2}, {2, 3}}, {0.9, 0.8, 0.95, 0.7}, 0, 3), 1e-9);
}
""",
    versions=[
        dict(
            name='Repeated passes over the edges',
            idea='Improve the probabilities along all edges until nothing changes.',
            approach=r"""
**Bellman–Ford.** After `i` passes, the best ways with up to `i` edges are known. A best way visits no node twice, so `n - 1` passes are enough. Usually, the loop ends much earlier.

* Time: **O(V · E)** — up to `V - 1` passes over all edges.
* Space: **O(V)** — one probability per node.
""",
            code=r"""
class MaxProbabilityPath {
public:
    double maxProbability(int n, const std::vector<std::vector<int>>& edges, const std::vector<double>& succProb,
                          int start, int end) {
        std::vector<double> best(n);
        best[start] = 1;
        bool changed = true;
        while (changed) {
            changed = false;
            for (int i = 0; i < std::ssize(edges); ++i) {
                int a = edges[i][0], b = edges[i][1];
                if (best[a] * succProb[i] > best[b]) {
                    best[b] = best[a] * succProb[i];
                    changed = true;
                }
                if (best[b] * succProb[i] > best[a]) {
                    best[a] = best[b] * succProb[i];
                    changed = true;
                }
            }
        }
        return best[end];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(P, E, W, s, t) {
  const N = P.map(([x, y], i) => ({ id: i, label: String(i), x, y })), B = P.map(() => 0), f = x => +x.toFixed(4); B[s] = 1; const V = (i, c, h) => [A.graph('graph', N, E.map(([a, b], j) => [a, b, String(W[j]), j === i ? c : '']), { hl: h || {} }), A.arr('best', B, { hl: h || {} })]; A.step(`Node ${s} is reached with probability 1.`, V(-1, '', { [s]: 'ok' })); let p = 0, ch = true; while (ch) { ch = false; p++; E.forEach(([a, b], i) => { let m = null; for (const [x, y] of [[a, b], [b, a]]) if (f(B[x] * W[i]) > B[y]) { B[y] = f(B[x] * W[i]); m = `${y} improves to ${B[x]} · ${W[i]} = ${B[y]}`; ch = true; A.step(`Pass ${p}: ${m}.`, V(i, 'ok', { [x]: 'sel', [y]: 'ok' })); } if (!m) A.step(`Pass ${p}: edge ${a}–${b} improves nothing.`, V(i, 'cur')); }); } A.step(`Nothing changed in pass ${p}. The answer is ${B[t]}.`, V(-1, '', { [t]: 'ok' }), A.text('Result', B[t], B[t] ? 'ok' : 'bad'));
}
A.scenario('Two ways', '0 to 2', () => run([[50, 150], [150, 40], [250, 150]], [[0, 1], [1, 2], [0, 2]], [0.5, 0.5, 0.2], 0, 2));
A.scenario('Four nodes', '0 to 3', () => run([[50, 100], [150, 40], [150, 160], [250, 100]], [[0, 1], [1, 3], [0, 2], [2, 3]], [0.9, 0.8, 0.95, 0.7], 0, 3));
""",
        ),
        dict(
            name='Dijkstra with a max-heap',
            idea='Dijkstra works for products of probabilities in [0, 1]: a path can only get less likely as it grows.',
            approach=r"""
**Dijkstra, maximising.** Multiplying by a probability never increases a value, just as adding a non-negative weight never decreases a
distance. So the node with the highest known probability is final when it is popped from a max-heap. Relax each neighbour with
`best[u] * p`; skip stale heap entries.

* Time: **O((V + E) log V)** — each edge can add a heap entry, and each heap operation is logarithmic.
* Space: **O(V + E)** — adjacency and heap.
""",
            code=r"""
class MaxProbabilityPath {
public:
    double maxProbability(int n, const std::vector<std::vector<int>>& edges, const std::vector<double>& succProb,
                          int start, int end) {
        int m = std::ssize(edges);
        std::vector<int> head(n);
        std::vector<int> next(2 * m);
        std::vector<int> to(2 * m);
        std::vector<double> prob(2 * m);
        std::fill(head.begin(), head.end(), -1);
        for (int i = 0; i < m; ++i)
            for (int side = 0; side < 2; ++side) {
                int e = 2 * i + side, u = edges[i][side], v = edges[i][1 - side];
                to[e] = v;
                prob[e] = succProb[i];
                next[e] = head[u];
                head[u] = e;
            }
        std::vector<double> best(n);
        best[start] = 1;
        auto heapOrder = [](const std::vector<double>& a, const std::vector<double>& b) { return b[0] > a[0]; };
        std::priority_queue<std::vector<double>, std::vector<std::vector<double>>, decltype(heapOrder)> heap(heapOrder);
        heap.push({1, static_cast<double>(start)});
        while (!heap.empty()) {
            std::vector<double> top = heap.top();
            heap.pop();
            int u = static_cast<int>(top[1]);
            if (top[0] < best[u]) continue;
            if (u == end) return top[0];
            for (int e = head[u]; e != -1; e = next[e]) {
                double p = top[0] * prob[e];
                if (p > best[to[e]]) {
                    best[to[e]] = p;
                    heap.push({p, static_cast<double>(to[e])});
                }
            }
        }
        return 0;
    }
};
""",
            trace=r"""
function run(n, edges, probs, s, t) {
  const nodes = [...Array(n).keys()].map(i => ({ id: i })), E = edges.map(([a, b], i) => [a, b, probs[i]]), best = new Array(n).fill(0), done = new Set();
  best[s] = 1;
  A.step(`Start at ${s} with probability 1. Always expand the most likely unfinished node.`, A.graph('graph', nodes, E, { hl: { [s]: 'cur' } }), A.arr('best', best));
  while (true) {
    let u = -1; for (let i = 0; i < n; i++) if (!done.has(i) && best[i] > 0 && (u < 0 || best[i] > best[u])) u = i;
    if (u < 0) { A.step(`${t} cannot be reached.`, A.text('Result', 0, 'bad')); return; }
    done.add(u);
    if (u === t) { A.step(`${t} is the most likely node left, so its probability ${+best[t].toFixed(4)} is final.`, A.graph('graph', nodes, E, { hl: { ...Object.fromEntries([...done].map(d => [d, 'dim'])), [t]: 'ok' } }), A.text('Result', +best[t].toFixed(4), 'ok')); return; }
    const upd = [];
    E.forEach(([a, b, p]) => { const v = a === u ? b : b === u ? a : -1; if (v >= 0 && !done.has(v) && best[u] * p > best[v]) { best[v] = best[u] * p; upd.push(v); } });
    A.step(`Finalise ${u} (${+best[u].toFixed(4)}). ${upd.length ? `Improve ${upd.map(v => `${v} to ${+best[v].toFixed(4)}`).join(', ')}.` : 'No improvements.'}`, A.graph('graph', nodes, E, { hl: { ...Object.fromEntries([...done].map(d => [d, 'dim'])), [u]: 'cur', ...Object.fromEntries(upd.map(v => [v, 'ok'])) } }), A.arr('best', best.map(x => +x.toFixed(4))));
  }
}
A.scenario('Two routes', 'start 0, end 2', () => run(3, [[0, 1], [1, 2], [0, 2]], [0.5, 0.5, 0.2], 0, 2));
A.scenario('Four nodes', 'start 0, end 3', () => run(4, [[0, 1], [1, 3], [0, 2], [2, 3]], [0.9, 0.8, 0.95, 0.7], 0, 3));
""",
        ),
    ],
)
