"""1928. Minimum Cost to Reach Destination in Time"""

PROBLEM = dict(
    num=1928,
    slug='minimum-cost-to-reach-destination-in-time',
    title='Minimum Cost to Reach Destination in Time',
    diff='Hard',
    topic='Shortest Path',
    spec=r"""
Roads `[x, y, time]` connect cities. Passing a city `j` costs `passingFees[j]`, also for the start 0 and the destination `n - 1`. Return the smallest cost to get from 0 to `n - 1` within `maxTime` minutes, or -1.

**Example**
```
maxTime = 30, edges = [[0,1,10],[1,2,10],[2,5,10],[0,3,1],[3,4,10],[4,5,15]],
fees = [5,1,2,20,20,3] → 11   (0, 1, 2, 5)
maxTime = 29, same map → 48   (0, 3, 4, 5)
```

**Constraints**
* `maxTime, n, edges.length <= 1000`
""",
    test=r"""
static MinCostInTime solution;

TEST(examples) {
    expectEqual(11, solution.minCost(30, {{0, 1, 10}, {1, 2, 10}, {2, 5, 10}, {0, 3, 1}, {3, 4, 10}, {4, 5, 15}},
                                     {5, 1, 2, 20, 20, 3}));
    expectEqual(48, solution.minCost(29, {{0, 1, 10}, {1, 2, 10}, {2, 5, 10}, {0, 3, 1}, {3, 4, 10}, {4, 5, 15}},
                                     {5, 1, 2, 20, 20, 3}));
    expectEqual(-1, solution.minCost(25, {{0, 1, 10}, {1, 2, 10}, {2, 5, 10}, {0, 3, 1}, {3, 4, 10}, {4, 5, 15}},
                                     {5, 1, 2, 20, 20, 3}));
    expectEqual(7, solution.minCost(5, {{0, 1, 9}, {1, 0, 5}}, {3, 4}));
}
""",
    versions=[
        dict(
            name='DP over time',
            idea='For every minute, store the smallest cost to be in each city at that time.',
            approach=r"""
**Table by minutes.** `cost[t][city]` is the smallest cost of arriving exactly at minute `t`. Fill it minute by minute, using every road in both directions. Travel times are positive, so earlier rows are complete.

* Time: **O(T · E)** — all roads for every minute.
* Space: **O(T · n)** — the table.
""",
            code=r"""
class MinCostInTime {
public:
    int minCost(int maxTime, const std::vector<std::vector<int>>& edges, const std::vector<int>& passingFees) {
        int n = std::ssize(passingFees), none = 1'000'000'000, best = none;
        std::vector<std::vector<int>> cost(maxTime + 1, std::vector<int>(n, none));
        cost[0][0] = passingFees[0];
        for (int t = 1; t <= maxTime; ++t) {
            for (const std::vector<int>& e : edges) {
                if (e[2] > t) continue;
                const std::vector<int>& before = cost[t - e[2]];
                cost[t][e[1]] = std::min(cost[t][e[1]], before[e[0]] + passingFees[e[1]]);
                cost[t][e[0]] = std::min(cost[t][e[0]], before[e[1]] + passingFees[e[0]]);
            }
            best = std::min(best, cost[t][n - 1]);
        }
        return best >= none ? -1 : best;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(T, E, F) {
  const n = F.length, C = [...Array(T + 1)].map(() => new Array(n).fill(Infinity)); C[0][0] = F[0]; const S = () => C.map(r => r.map(x => (x === Infinity ? '' : x))); A.step('Row: minute, column: city. Start in city 0.', A.grid('smallest cost', S(), { hl: { '0,0': 'ok' } })); let b = Infinity; for (let t = 1; t <= T; t++) { const hl = {}; for (const [x, y, m] of E) if (m <= t) for (const [p, q] of [[x, y], [y, x]]) if (C[t - m][p] + F[q] < C[t][q]) { C[t][q] = C[t - m][p] + F[q]; hl[`${t},${q}`] = q === n - 1 ? 'ok' : 'cur'; } b = Math.min(b, C[t][n - 1]); A.step(Object.keys(hl).length ? `Minute ${t}: ${Object.keys(hl).map(k => `city ${k.split(',')[1]} for $${C[t][k.split(',')[1]]}`).join(', ')}.` : `Minute ${t}: no arrival.`, A.grid('smallest cost', S(), { hl }), A.vars({ best: b === Infinity ? '–' : b })); } A.step(b === Infinity ? 'Never reached.' : `Smallest cost: ${b}.`, A.text('Result', b === Infinity ? -1 : b, b === Infinity ? 'bad' : 'ok'));
}
A.scenario('Four cities', '6 minutes', () => run(6, [[0, 1, 2], [1, 3, 3], [0, 2, 1], [2, 3, 2]], [1, 2, 9, 1]));
""",
        ),
        dict(
            name='Dijkstra by cost, pruned by time',
            idea='Expand the cheapest state first; a city is worth visiting again only if it is reached faster than ever before.',
            approach=r"""
**Two goals.** The heap delivers states `(cost, time, city)` by cost, then time. Whenever a city is taken out with a later or equal time than an earlier, cheaper visit, the state is useless. The first arrival at the destination is the cheapest within the time limit.

* Time: **O(E · T · log(E · T))** — each city can improve its time at most `T = maxTime` times.
* Space: **O(E · T)** — states in the heap in the worst case.
""",
            code=r"""
class MinCostInTime {
public:
    int minCost(int maxTime, const std::vector<std::vector<int>>& edges, const std::vector<int>& passingFees) {
        int n = std::ssize(passingFees);
        std::vector<std::vector<std::vector<int>>> roads(n);
        for (const std::vector<int>& e : edges) {
            roads[e[0]].push_back({e[1], e[2]});
            roads[e[1]].push_back({e[0], e[2]});
        }
        std::vector<int> fastest(n, INT_MAX);
        auto queueOrder = [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? a[0] > b[0] : a[1] > b[1];
        };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(queueOrder)> queue(queueOrder);
        queue.push({passingFees[0], 0, 0});
        while (!queue.empty()) {
            std::vector<int> s = queue.top();
            queue.pop();
            int cost = s[0], time = s[1], city = s[2];
            if (city == n - 1) return cost;
            if (time >= fastest[city]) continue;
            fastest[city] = time;
            for (const std::vector<int>& r : roads[city]) {
                int arrival = time + r[1];
                if (arrival <= maxTime && arrival < fastest[r[0]])
                    queue.push({cost + passingFees[r[0]], arrival, r[0]});
            }
        }
        return -1;
    }
};
""",
            trace=r"""
const POS = [[40, 140], [140, 50], [270, 50], [120, 230], [250, 230], [370, 140]];
function run(T, E, F) {
  const n = F.length, N = F.map((f, i) => ({ id: i, label: `${i} ($${f})`, x: POS[i][0], y: POS[i][1] })), G = E.map(e => [e[0], e[1], e[2]]), fast = {}; let Q = [[F[0], 0, 0]]; const V = c => [A.graph('cities with fees, roads with minutes', N, G, { hl: { ...Object.fromEntries(Object.keys(fast).map(k => [k, 'sel'])), ...(c === undefined ? {} : { [c]: 'cur' }) } }), A.arr('queue: cost, minutes, city', Q.map(q => `$${q[0]}, ${q[1]} min, ${q[2]}`), { noIdx: true })]; A.step(`At most ${T} minutes. The start costs $${F[0]}.`, V()); while (Q.length) { const [c, t, u] = Q.shift(); if (u === n - 1) { A.step(`City ${u} is reached with $${c} after ${t} minutes. Nothing cheaper is left.`, V(u)); A.step(`Smallest cost: ${c}.`, A.text('Result', c, 'ok')); return; } if (t >= (fast[u] ?? Infinity)) { A.step(`City ${u} after ${t} minutes: it was reached faster before, skip.`, V(u)); continue; } fast[u] = t; const late = []; E.forEach(([a, b, m]) => { const v = a === u ? b : b === u ? a : -1; if (v < 0 || t + m >= (fast[v] ?? Infinity)) return; if (t + m > T) late.push(v); else Q.push([c + F[v], t + m, v]); }); Q.sort((a, b) => a[0] - b[0] || a[1] - b[1]); A.step(`Take city ${u}: $${c}, ${t} minutes.${late.length ? ` City ${late.join(', ')} would be too late.` : ''}`, V(u)); } A.step('No way is fast enough.', A.text('Result', -1, 'bad'));
}
const E0 = [[0, 1, 10], [1, 2, 10], [2, 5, 10], [0, 3, 1], [3, 4, 10], [4, 5, 15]], F0 = [5, 1, 2, 20, 20, 3];
A.scenario('Enough time for the cheap way', '30 minutes', () => run(30, E0, F0));
A.scenario('Only the fast way fits', '29 minutes', () => run(29, E0, F0));
""",
        ),
    ],
)
