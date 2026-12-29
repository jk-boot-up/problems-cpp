"""787. Cheapest Flights Within K Stops"""

PROBLEM = dict(
    num=787,
    slug='cheapest-flights-within-k-stops',
    title='Cheapest Flights Within K Stops',
    diff='Medium',
    topic='Graph General',
    spec=r"""
`flights[i] = [from, to, price]`. Return the cheapest price from `src` to `dst` using at most `k` stops (k + 1 flights), or `-1`.

**Example**
```
n = 4, flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], src = 0, dst = 3, k = 1 → 700
n = 3, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst = 2, k = 0 → 500
```

**Constraints**
* `1 <= n <= 100`; `0 <= k < n`
""",
    test=r"""
static CheapestFlights solution;

TEST(examples) {
    expectEqual(
        700, solution.findCheapestPrice(4, {{0, 1, 100}, {1, 2, 100}, {2, 0, 100}, {1, 3, 600}, {2, 3, 200}}, 0, 3, 1));
    expectEqual(200, solution.findCheapestPrice(3, {{0, 1, 100}, {1, 2, 100}, {0, 2, 500}}, 0, 2, 1));
    expectEqual(500, solution.findCheapestPrice(3, {{0, 1, 100}, {1, 2, 100}, {0, 2, 500}}, 0, 2, 0));
}
""",
    versions=[
        dict(
            name='Follow all routes',
            idea='Continue each flight until the stops are used up.',
            approach=r"""
**Depth-first search.** From a city, try every departing flight with one stop less. At most `k + 1` flights are allowed, so circles end by themselves. The same city with the same rest of stops may be visited many times.

* Time: **O(E · d^k)** — `d` is the largest number of flights from one city; each call scans all `E` flights.
* Space: **O(k)** — recursion depth.
""",
            code=r"""
class CheapestFlights {
public:
    int findCheapestPrice(int /* n */, const std::vector<std::vector<int>>& flights, int src, int dst, int k) {
        long long price = cheapest(flights, src, dst, k + 1);
        return price >= INT_MAX ? -1 : static_cast<int>(price);
    }

private:
    long long cheapest(const std::vector<std::vector<int>>& flights, int city, int dst, int left) {
        if (city == dst) return 0;
        long long best = INT_MAX;
        if (left == 0) return best;
        for (const std::vector<int>& f : flights)
            if (f[0] == city) best = std::min(best, f[2] + cheapest(flights, f[1], dst, left - 1));
        return best;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(n, F, s, d, k, P) {
  const N = P.map(([x, y], i) => ({ id: i, label: String(i), x, y })); let b = Infinity; const V = (h, c) => [A.graph('flights', N, F.map(([a, t, p], i) => [a, t, String(p), h.includes(i) ? c : '']), { directed: true, hl: { [s]: 'cur', [d]: 'alt' } }), A.vars({ best: b === Infinity ? 'none' : b })]; A.step(`From ${s} to ${d} with at most ${k} stop${k === 1 ? '' : 's'}.`, V([], 'ok')); const f = (c, l, t, W, R) => { if (c === d) { const m = t < b; b = Math.min(b, t); A.step(`Route ${R.join(' → ')}: ${t}${m ? ', the best so far' : ', not better'}.`, V(W, 'ok')); return; } if (!l) { A.step(`Route ${R.join(' → ')}: no more stops allowed.`, V(W, 'bad')); return; } F.forEach(([a, x, p], i) => { if (a !== c) return; A.step(`Fly from ${a} to ${x} for ${p}.`, V([...W, i], 'cur')); f(x, l - 1, t + p, [...W, i], [...R, x]); }); }; f(s, k + 1, 0, [], [s]); const r = b === Infinity ? -1 : b; A.step(`Cheapest price ${r}.`, A.text('Result', r, r < 0 ? 'bad' : 'ok'));
}
A.scenario('One stop', 'from 0 to 3', () => run(4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1, [[60, 40], [220, 40], [140, 150], [320, 150]]));
A.scenario('No stop', 'from 0 to 2', () => run(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0, [[60, 100], [180, 30], [300, 100]]));
""",
        ),
        dict(
            name='Bellman–Ford with k + 1 rounds',
            idea='Bellman–Ford limited to k + 1 rounds: round i finds the cheapest prices using at most i flights.',
            approach=r"""
**Bounded relaxation.** Keep `cost[]` (∞ except `src = 0`). Repeat `k + 1` times: copy `cost` to `next`, and for each flight relax
`next[to] = min(next[to], cost[from] + price)`, reading from the **previous** round so each round adds at most one flight.

* Time: **O(k · E)** — k + 1 rounds over all flights.
* Space: **O(n)** — two price arrays.
""",
            code=r"""
class CheapestFlights {
public:
    int findCheapestPrice(int n, const std::vector<std::vector<int>>& flights, int src, int dst, int k) {
        int inf = INT_MAX;
        std::vector<int> cost(n, inf);
        cost[src] = 0;
        for (int round = 0; round <= k; ++round) {
            std::vector<int> next = cost;
            for (const std::vector<int>& f : flights) {
                if (cost[f[0]] != inf && cost[f[0]] + f[2] < next[f[1]]) next[f[1]] = cost[f[0]] + f[2];
            }
            cost = std::move(next);
        }
        return cost[dst] == inf ? -1 : cost[dst];
    }
};
""",
            trace=r"""
function run(n, flights, src, dst, k) {
  const nodes = [...Array(n)].map((_, i) => ({ id: i, label: i })), f = c => (c === Infinity ? '∞' : c);
  let cost = new Array(n).fill(Infinity); cost[src] = 0;
  A.step(`Round i finds the cheapest prices using at most i flights. We may take ${k + 1} flight${k ? 's' : ''}.`, A.graph('flights', nodes, flights.map(([a, b, p]) => [a, b, p]), { directed: true, hl: { [src]: 'cur', [dst]: 'alt' } }), A.arr('cost', cost.map(f)));
  for (let r = 0; r <= k; r++) {
    const next = cost.slice(), used = [];
    for (const [a, b, p] of flights) if (cost[a] !== Infinity && cost[a] + p < next[b]) { next[b] = cost[a] + p; used.push([a, b]); }
    cost = next;
    A.step(`Round ${r + 1}: each flight extends a route found in the previous round.`, A.graph('flights', nodes, flights.map(([a, b, p]) => [a, b, p, used.some(([x, y]) => x === a && y === b) ? 'ok' : '']), { directed: true, hl: { [src]: 'cur', [dst]: 'alt' } }), A.arr('cost', cost.map(f), { hl: Object.fromEntries(used.map(([, b]) => [b, 'ok'])) }));
  }
  A.step(cost[dst] === Infinity ? 'The destination is unreachable within the stop limit.' : `Cheapest price within ${k} stop${k === 1 ? '' : 's'}: ${cost[dst]}.`, A.text('Result', cost[dst] === Infinity ? -1 : cost[dst], 'ok'));
}
A.scenario('k = 1', 'n = 4, src = 0, dst = 3', () => run(4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1));
A.scenario('k = 0', 'n = 3, src = 0, dst = 2', () => run(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0));
""",
        ),
    ],
)
