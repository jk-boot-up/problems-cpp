"""2187. Minimum Time to Complete Trips"""

PROBLEM = dict(
    num=2187,
    slug='minimum-time-to-complete-trips',
    title='Minimum Time to Complete Trips',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
Bus `i` needs `time[i]` per trip and drives without pause; all buses drive independently. Return the shortest time in which they complete at least `totalTrips` trips together.

**Example**
```
time = [1,2,3], totalTrips = 5 → 3
time = [2], totalTrips = 1     → 2
```

**Constraints**
* `1 <= time.length <= 10^5`, `1 <= time[i], totalTrips <= 10^7`
""",
    test=r"""
static MinimumTripTime solution;

TEST(examples) {
    expectEqual(3LL, solution.minimumTime({1, 2, 3}, 5));
    expectEqual(2LL, solution.minimumTime({2}, 1));
    expectEqual(1000000LL, solution.minimumTime({10000000, 1000}, 1000));
    expectEqual(25LL, solution.minimumTime({5, 10, 10}, 9));
}
""",
    versions=[
        dict(
            name='Next finished trip from a heap',
            idea='Take the trip that ends first, again and again.',
            approach=r"""
**Simulation.** The heap holds the end of the current trip of each bus. The end of trip number `totalTrips` is the answer.

* Time: **O(k log n)** — one heap operation for each of the `k` trips.
* Space: **O(n)** — one entry per bus.
""",
            code=r"""
class MinimumTripTime {
public:
    long long minimumTime(const std::vector<int>& time, int totalTrips) {
        // end, duration
        auto endsOrder = [](const std::vector<long long>& a, const std::vector<long long>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<long long>, std::vector<std::vector<long long>>, decltype(endsOrder)> ends(
            endsOrder);
        for (int t : time) ends.push({t, t});
        long long now = 0;
        for (int trip = 0; trip < totalTrips; ++trip) {
            std::vector<long long> bus = ends.top();
            ends.pop();
            now = bus[0];
            bus[0] += bus[1];
            ends.push(std::move(bus));
        }
        return now;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(T, k) {
  const E = T.slice(); let n = 0; A.step('End of the current trip of each bus.', A.arr('time', T), A.arr('trip ends at', E)); for (let j = 1; j <= k; j++) { const i = E.indexOf(Math.min(...E)); n = E[i]; E[i] += T[i]; A.step(`Trip ${j}: bus ${i} finishes at ${n}; its next trip ends at ${E[i]}.`, A.arr('time', T, { hl: { [i]: 'cur' } }), A.arr('trip ends at', E, { hl: { [i]: 'ok' } }), A.vars({ time: n })); } A.step(`Shortest time: ${n}.`, A.text('Result', n, 'ok'));
}
A.scenario('Seven trips', '4 buses', () => run([3, 4, 7, 9], 7));
""",
        ),
        dict(
            name='Search the time',
            idea='In a given time, the number of trips is easy to count, and it never falls with more time.',
            approach=r"""
**Binary search on the answer.** In time `t`, bus `i` makes `⌊t / time[i]⌋` trips. The fastest bus alone needs `min · totalTrips`, which is the upper bound; it also keeps the sum of trips small enough for a `long long`.

* Time: **O(n log(min · total))** — up to 47 rounds over all buses.
* Space: **O(1)**
""",
            code=r"""
class MinimumTripTime {
public:
    long long minimumTime(const std::vector<int>& time, int totalTrips) {
        int fastest = INT_MAX;
        for (int t : time) fastest = std::min(fastest, t);
        long long lo = fastest, hi = static_cast<long long>(fastest) * totalTrips;
        while (lo < hi) {
            long long mid = std::midpoint(lo, hi), trips = 0;
            for (int t : time) trips += mid / t;
            if (trips >= totalTrips) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
};
""",
            trace=r"""
function run(T, k) {
  const f = Math.min(...T); let l = f, h = f * k; A.step(`The fastest bus alone needs ${f} × ${k} = ${h}.`, A.arr('time', T), A.vars({ low: l, high: h })); while (l < h) { const m = Math.floor((l + h) / 2), c = T.map(t => Math.floor(m / t)), s = c.reduce((a, b) => a + b), o = s >= k; A.step(`Time ${m}: ${s} trips. ${o ? 'Enough, try less.' : 'Too few.'}`, A.arr('time', T), A.arr('trips', c, { hl: Object.fromEntries(c.map((x, i) => [i, o ? 'ok' : 'bad'])) }), A.vars({ low: l, high: h })); if (o) h = m; else l = m + 1; } A.step(`Shortest time: ${l}.`, A.text('Result', l, 'ok'));
}
A.scenario('Three buses', '9 trips', () => run([5, 10, 10], 9));
A.scenario('Seven trips', '4 buses', () => run([3, 4, 7, 9], 7));
""",
        ),
    ],
)
