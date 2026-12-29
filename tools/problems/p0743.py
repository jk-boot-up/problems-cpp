"""743. Network Delay Time"""

PROBLEM = dict(
    num=743,
    slug='network-delay-time',
    title='Network Delay Time',
    diff='Medium',
    topic='Graph General',
    spec=r"""
`times[i] = [u, v, w]` is a directed edge from node `u` to `v` taking `w` time. A signal starts at node `k`. Return the time for all `n`
nodes to receive it, or `-1` if some node never does.

**Example**
```
times = [[2,1,1],[2,3,1],[3,4,1]], n = 4, k = 2 → 2
times = [[1,2,1]], n = 2, k = 2                  → -1
```

**Constraints**
* `1 <= k <= n <= 100`; `1 <= times.length <= 6000`; `0 <= w <= 100`
""",
    test=r"""
static NetworkDelayTime solution;

TEST(examples) {
    expectEqual(2, solution.networkDelayTime({{2, 1, 1}, {2, 3, 1}, {3, 4, 1}}, 4, 2));
    expectEqual(1, solution.networkDelayTime({{1, 2, 1}}, 2, 1));
    expectEqual(-1, solution.networkDelayTime({{1, 2, 1}}, 2, 2));
}

TEST(shorterIndirectPath) { expectEqual(3, solution.networkDelayTime({{1, 2, 5}, {1, 3, 1}, {3, 2, 2}}, 3, 1)); }
""",
    versions=[
        dict(
            name='Improve in rounds',
            idea='Bellman–Ford: go through all connections until no arrival gets earlier.',
            approach=r"""
**Relaxation.** All arrival times are unknown at first, except for the start. A connection improves its target if the way over it is shorter. After at most `V - 1` rounds, all times are final.

* Time: **O(V · E)** — `V - 1` rounds over `E` connections in the worst case.
* Space: **O(V)** — the arrival times.
""",
            code=r"""
class NetworkDelayTime {
public:
    int networkDelayTime(const std::vector<std::vector<int>>& times, int n, int k) {
        int unknown = INT_MAX / 2;
        std::vector<int> arrival(n + 1, unknown);
        arrival[0] = arrival[k] = 0;
        bool changed = true;
        while (changed) {
            changed = false;
            for (const std::vector<int>& t : times) {
                if (arrival[t[0]] + t[2] >= arrival[t[1]]) continue;
                arrival[t[1]] = arrival[t[0]] + t[2];
                changed = true;
            }
        }
        int last = *std::max_element(arrival.begin(), arrival.end());
        return last >= unknown ? -1 : last;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(E, n, k, P) {
  const D = new Array(n + 1).fill(Infinity); D[k] = 0; const N = P.map(([x, y], i) => ({ id: i + 1, label: String(i + 1), x, y })), V = (e, c, r) => [A.graph('network', N, E.map((x, i) => [x[0], x[1], String(x[2]), i === e ? c : '']), { directed: true, hl: { [k]: 'cur', ...(e >= 0 ? { [E[e][1]]: c } : {}) } }), A.map('arrival', Object.fromEntries(N.map(x => [x.id, D[x.id] === Infinity ? '?' : D[x.id]])), {}), A.vars({ round: r })]; A.step(`The signal starts at ${k}.`, V(-1, '', 0)); for (let r = 1; ; r++) { let ch = false; E.forEach(([a, b, w], i) => { const o = D[a] + w < D[b]; if (o) { D[b] = D[a] + w; ch = true; } A.step(D[a] === Infinity ? `${a} → ${b}: ${a} is not reached yet.` : o ? `${a} → ${b}: arrive at ${D[b]}.` : `${a} → ${b}: ${D[a] + w} is not earlier than ${D[b]}.`, V(i, o ? 'ok' : 'bad', r)); }); if (!ch) break; } const m = Math.max(...D.slice(1)); A.step(m === Infinity ? 'Some node is never reached.' : `The last node gets it at ${m}.`, A.text('Result', m === Infinity ? -1 : m, m === Infinity ? 'bad' : 'ok'));
}
const P = [[60, 100], [180, 40], [180, 160], [300, 100]];
A.scenario('Indirect way is shorter', 'start 1', () => run([[1, 2, 5], [1, 3, 1], [3, 2, 2], [2, 4, 1]], 4, 1, P));
A.scenario('Node out of reach', 'start 2', () => run([[1, 2, 5], [2, 3, 1], [2, 4, 4]], 4, 2, P));
""",
        ),
        dict(
            name='Dijkstra with a heap',
            idea='Dijkstra from the source; the answer is the largest shortest-path distance (or -1 if a node is unreachable).',
            approach=r"""
**Dijkstra.** Build adjacency lists. Pop the closest unsettled node from a min-heap, settle it, and relax its edges. The latest settle time is
the answer if all `n` nodes were settled.

* Time: **O(E log V)** — each edge may push one heap entry.
* Space: **O(V + E)** — graph, distances and heap.
""",
            code=r"""
class NetworkDelayTime {
public:
    int networkDelayTime(const std::vector<std::vector<int>>& times, int n, int k) {
        std::vector<std::vector<std::vector<int>>> graph(n + 1);
        for (const std::vector<int>& t : times) graph[t[0]].push_back({t[1], t[2]});
        std::vector<int> dist(n + 1, INT_MAX);
        dist[k] = 0;
        auto heapOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] > b[1]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        heap.push({k, 0});
        int settled = 0, latest = 0;
        std::vector<bool> done(n + 1);
        while (!heap.empty()) {
            std::vector<int> cur = heap.top();
            heap.pop();
            int u = cur[0];
            if (done[u]) continue;
            done[u] = true;
            ++settled;
            latest = cur[1];
            for (const std::vector<int>& e : graph[u]) {
                if (cur[1] + e[1] < dist[e[0]]) {
                    dist[e[0]] = cur[1] + e[1];
                    heap.push({e[0], dist[e[0]]});
                }
            }
        }
        return settled == n ? latest : -1;
    }
};
""",
            trace=r"""
function run(times, n, k) {
  const nodes = [...Array(n)].map((_, i) => ({ id: i + 1, label: i + 1 })), edges = times.map(([u, v, w]) => [u, v, w]);
  const dist = new Array(n + 1).fill(Infinity), done = new Set(); dist[k] = 0; const heap = [[k, 0]];
  const f = d => (d === Infinity ? '∞' : d);
  A.step(`The signal starts at node ${k}. Always settle the closest unsettled node next.`, A.graph('network', nodes, edges, { directed: true, hl: { [k]: 'cur' } }), A.arr('dist', dist.slice(1).map(f)));
  while (heap.length) {
    heap.sort((a, b) => a[1] - b[1]); const [u, d] = heap.shift();
    if (done.has(u)) continue; done.add(u);
    const relaxed = [];
    for (const [a, b, w] of times) if (a === u && d + w < dist[b]) { dist[b] = d + w; heap.push([b, dist[b]]); relaxed.push(b); }
    A.step(`Settle node ${u} at time ${d}.${relaxed.length ? ` Its edges improve node${relaxed.length > 1 ? 's' : ''} ${relaxed.join(', ')}.` : ''}`, A.graph('network', nodes, edges.map(([a, b, w]) => [a, b, w, a === u ? 'cur' : '']), { directed: true, hl: Object.fromEntries([...done].map(x => [x, x === u ? 'cur' : 'ok'])) }), A.arr('dist', dist.slice(1).map(f), { hl: Object.fromEntries(relaxed.map(x => [x - 1, 'sel'])) }));
  }
  const ans = done.size === n ? Math.max(...dist.slice(1)) : -1;
  A.step(ans < 0 ? 'Some node was never reached: -1.' : `Every node is reached; the last one gets the signal at time ${ans}.`, A.text('Result', ans, ans < 0 ? 'bad' : 'ok'));
}
A.scenario('Shorter indirect path', 'n = 4, k = 1', () => run([[1, 2, 5], [1, 3, 1], [3, 2, 2], [2, 4, 1]], 4, 1));
""",
        ),
    ],
)
