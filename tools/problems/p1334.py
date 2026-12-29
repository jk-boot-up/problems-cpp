"""1334. Find the City With the Smallest Number of Neighbors at a Threshold Distance"""

PROBLEM = dict(
    num=1334,
    slug='find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance',
    title='Find the City With the Smallest Number of Neighbors at a Threshold Distance',
    diff='Medium',
    topic='Shortest Path',
    spec=r"""
The cities `0 … n-1` are connected by roads with lengths. Return the city from which the fewest other cities can be reached within `distanceThreshold`; on a tie, the largest number.

**Example**
```
n = 4, [[0,1,3],[1,2,1],[1,3,4],[2,3,1]], threshold 4 → 3
```

**Constraints**
* `2 <= n <= 100`
""",
    test=r"""
static CityWithFewestNeighbors solution;

TEST(examples) {
    expectEqual(3, solution.findTheCity(4, {{0, 1, 3}, {1, 2, 1}, {1, 3, 4}, {2, 3, 1}}, 4));
    expectEqual(0, solution.findTheCity(5, {{0, 1, 2}, {0, 4, 8}, {1, 2, 3}, {1, 4, 2}, {2, 3, 1}, {3, 4, 1}}, 2));
    expectEqual(2, solution.findTheCity(3, {{0, 1, 1}}, 5));
}
""",
    versions=[
        dict(
            name='Dijkstra from each city',
            idea='Search from every city and stop at the threshold.',
            approach=r"""
**Priority queue.** Always take the nearest city that is still open. Distances above the threshold are never needed, so these ways are not followed. This is good for sparse graphs or small thresholds.

* Time: **O(n · m · log n)** — one search per city; O(n³ log n) if all pairs are connected.
* Space: **O(n + m)** — lists, distances and queue; with many roads O(n²).
""",
            code=r"""
class CityWithFewestNeighbors {
public:
    int findTheCity(int n, const std::vector<std::vector<int>>& edges, int distanceThreshold) {
        std::vector<std::vector<std::vector<int>>> roads(n);
        for (const std::vector<int>& e : edges) {
            roads[e[0]].push_back({e[1], e[2]});
            roads[e[1]].push_back({e[0], e[2]});
        }
        int best = -1, fewest = n;
        for (int i = 0; i < n; ++i) {
            int near = reachable(roads, i, distanceThreshold);
            if (near <= fewest) {
                fewest = near;
                best = i;
            }
        }
        return best;
    }

private:
    int reachable(const std::vector<std::vector<std::vector<int>>>& roads, int start, int limit) {
        std::vector<bool> done(roads.size());
        auto queueOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] > b[1]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(queueOrder)> queue(queueOrder);
        queue.push({start, 0});
        int found = -1;  // the start itself does not count
        while (!queue.empty()) {
            std::vector<int> top = queue.top();
            queue.pop();
            if (done[top[0]]) continue;
            done[top[0]] = true;
            ++found;
            for (const std::vector<int>& road : roads[top[0]])
                if (!done[road[0]] && top[1] + road[1] <= limit) queue.push({road[0], top[1] + road[1]});
        }
        return found;
    }
};
""",
            tc='n3',
            sc='n2',
            trace=r"""
function run(n, E, t, P) {
  const N = P.map(([x, y], i) => ({ id: i, x, y })), C = new Array(n).fill(''); A.step(`Search from every city, up to distance ${t}.`, A.graph('cities', N, E)); for (let s = 0; s < n; s++) { const D = {}, q = [[0, s]]; while (q.length) { q.sort((a, b) => a[0] - b[0]); const [d, u] = q.shift(); if (u in D) continue; D[u] = d; for (const [a, b, w] of E) { const v = a === u ? b : b === u ? a : -1; if (v >= 0 && !(v in D) && d + w <= t) q.push([d + w, v]); } A.step(`From ${s}: city ${u} at distance ${d}.`, A.graph('cities', N, E, { hl: { ...Object.fromEntries(Object.keys(D).map(k => [k, 'ok'])), [u]: 'cur' } }), A.arr('open: distance to city', q.map(e => `${e[0]} to ${e[1]}`), { noIdx: true }), A.arr('cities in reach', C)); } C[s] = Object.keys(D).length - 1; } const m = Math.min(...C), b = C.lastIndexOf(m); A.step(`City ${b} reaches only ${m}.`, A.arr('cities in reach', C, { hl: { [b]: 'ok' } }), A.text('Result', b, 'ok'));
}
A.scenario('Four cities', 'threshold 4', () => run(4, [[0, 1, 3], [1, 2, 1], [1, 3, 4], [2, 3, 1]], 4, [[40, 40], [180, 40], [180, 170], [320, 105]]));
""",
        ),
        dict(
            name='Floyd–Warshall',
            idea='Compute all distances by allowing one more intermediate city at a time.',
            approach=r"""
**All pairs.** After step `k`, `d[i][j]` is the shortest way that uses only the cities `0 … k` in between. A new way consists of `i → k` and `k → j`. Afterwards, count the entries of each row within the threshold; `<=` keeps the largest number on ties.

* Time: **O(n³)** — three loops.
* Space: **O(n²)** — the distances.
""",
            code=r"""
class CityWithFewestNeighbors {
public:
    int findTheCity(int n, const std::vector<std::vector<int>>& edges, int distanceThreshold) {
        std::vector<std::vector<int>> d(n, std::vector<int>(n));
        for (int i = 0; i < n; ++i) {
            std::fill(d[i].begin(), d[i].end(), 1'000'000'000);
            d[i][i] = 0;
        }
        for (const std::vector<int>& e : edges) d[e[0]][e[1]] = d[e[1]][e[0]] = e[2];
        for (int k = 0; k < n; ++k)
            for (int i = 0; i < n; ++i)
                for (int j = 0; j < n; ++j) d[i][j] = std::min(d[i][j], d[i][k] + d[k][j]);
        int best = -1, fewest = n;
        for (int i = 0; i < n; ++i) {
            int near = 0;
            for (int j = 0; j < n; ++j)
                if (i != j && d[i][j] <= distanceThreshold) ++near;
            if (near <= fewest) {
                fewest = near;
                best = i;
            }
        }
        return best;
    }
};
""",
            trace=r"""
function run(n, E, t, P) {
  const D = [...Array(n)].map((_, i) => [...Array(n)].map((_, j) => (i === j ? 0 : Infinity))), S = () => D.map(r => r.map(x => (x === Infinity ? '∞' : x))), N = P.map(([x, y], i) => ({ id: i, x, y })), G = h => A.graph('cities', N, E, { hl: h }); E.forEach(([a, b, w]) => (D[a][b] = D[b][a] = w)); A.step('Only direct roads at first.', G({}), A.grid('distance', S())); for (let k = 0; k < n; k++) { const h = {}; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (D[i][k] + D[k][j] < D[i][j]) { D[i][j] = D[i][k] + D[k][j]; h[`${i},${j}`] = 'ok'; } const c = Object.keys(h).length / 2; A.step(`Allow ways through city ${k}: ${c ? `${c} pair${c > 1 ? 's' : ''} get closer` : 'no improvement'}.`, G({ [k]: 'cur' }), A.grid('distance', S(), { hl: h })); } const C = D.map((r, i) => r.filter((x, j) => i !== j && x <= t).length), m = Math.min(...C), b = C.lastIndexOf(m); const h = {}; D.forEach((r, i) => r.forEach((x, j) => { if (i !== j && x <= t) h[`${i},${j}`] = 'ok'; })); A.step(`Distances up to ${t} count.`, A.grid('distance', S(), { hl: h }), A.arr('cities in reach', C, { hl: { [b]: 'cur' } })); A.step(`City ${b} reaches only ${m}.`, G({ [b]: 'ok' }), A.text('Result', b, 'ok'));
}
A.scenario('Four cities', 'threshold 4', () => run(4, [[0, 1, 3], [1, 2, 1], [1, 3, 4], [2, 3, 1]], 4, [[40, 40], [180, 40], [180, 170], [320, 105]]));
A.scenario('Five cities', 'threshold 2', () => run(5, [[0, 1, 2], [0, 4, 8], [1, 2, 3], [1, 4, 2], [2, 3, 1], [3, 4, 1]], 2, [[40, 105], [150, 30], [300, 30], [300, 180], [150, 180]]));
""",
        ),
    ],
)
