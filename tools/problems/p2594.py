"""2594. Minimum Time to Repair Cars"""

PROBLEM = dict(
    num=2594,
    slug='minimum-time-to-repair-cars',
    title='Minimum Time to Repair Cars',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
A mechanic of rank `r` repairs `n` cars in `r · n²` minutes. All work at the same time. Return the shortest time to repair `cars` cars.

**Example**
```
ranks = [4,2,3,1], cars = 10 → 16
ranks = [5,1,8], cars = 6    → 16
```

**Constraints**
* `1 <= ranks.length <= 10^5`, `1 <= ranks[i] <= 100`, `1 <= cars <= 10^6`
""",
    test=r"""
static RepairCars solution;

TEST(examples) {
    expectEqual(16LL, solution.repairCars({4, 2, 3, 1}, 10));
    expectEqual(16LL, solution.repairCars({5, 1, 8}, 6));
    expectEqual(100000000000000LL, solution.repairCars({100}, 1000000));
}
""",
    versions=[
        dict(
            name='Assign one car after another',
            idea='Give each car to the mechanic who would finish it first.',
            approach=r"""
**Heap.** The heap is ordered by the time at which a mechanic would be finished with one more car. Take the top, give the car, and insert the next time `r · (n + 1)²`. The time of the last car is the answer.

* Time: **O(c log m)** — one heap operation per car.
* Space: **O(m)** — the heap.
""",
            code=r"""
class RepairCars {
public:
    long long repairCars(const std::vector<int>& ranks, int cars) {
        // time, rank, cars
        auto nextOrder = [](const std::vector<long long>& a, const std::vector<long long>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<long long>, std::vector<std::vector<long long>>, decltype(nextOrder)> next(
            nextOrder);
        for (int r : ranks) next.push({r, r, 1});
        long long time = 0;
        for (int i = 0; i < cars; ++i) {
            std::vector<long long> m = next.top();
            next.pop();
            time = m[0];
            ++m[2];
            m[0] = m[1] * m[2] * m[2];
            next.push(std::move(m));
        }
        return time;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(R, c) {
  const n = R.map(() => 0), T = () => R.map((r, i) => r * (n[i] + 1) ** 2); let t = 0; A.step('When would each mechanic finish one more car?', A.arr('ranks', R), A.arr('time with one more car', T())); for (let k = 1; k <= c; k++) { const x = T(), i = x.indexOf(Math.min(...x)); t = x[i]; n[i]++; A.step(`Car ${k}: the mechanic of rank ${R[i]} finishes it at ${t}.`, A.arr('cars', n, { hl: { [i]: 'ok' } }), A.arr('time with one more car', T(), { hl: { [i]: 'cur' } })); } A.step(`${t} minutes.`, A.text('Result', t, 'ok'));
}
A.scenario('Four mechanics', '10 cars', () => run([4, 2, 3, 1], 10));
""",
        ),
        dict(
            name='Search the time',
            idea='In a given time, a mechanic of rank r repairs the square root of time / r cars.',
            approach=r"""
**Binary search on the answer.** For a time `t`, add `⌊√(t / r)⌋` over all mechanics. More time never means fewer cars. The first mechanic alone needs `r · cars²` minutes, which is an upper bound.

* Time: **O(m log(r · c²))** — `m` mechanics, `c` cars; at most 47 rounds.
* Space: **O(1)**
""",
            code=r"""
class RepairCars {
public:
    long long repairCars(const std::vector<int>& ranks, int cars) {
        long long lo = 1, hi = static_cast<long long>(ranks[0]) * cars * cars;
        while (lo < hi) {
            long long time = std::midpoint(lo, hi), repaired = 0;
            for (int r : ranks) repaired += static_cast<long long>(std::sqrt(static_cast<double>(time / r)));
            if (repaired >= cars) hi = time;
            else lo = time + 1;
        }
        return lo;
    }
};
""",
            trace=r"""
function run(R, c) {
  let l = 1, h = R[0] * c * c; A.step(`The first mechanic alone needs ${h} minutes.`, A.arr('ranks', R), A.vars({ low: l, high: h })); while (l < h) { const t = Math.floor((l + h) / 2), n = R.map(r => Math.floor(Math.sqrt(t / r))), s = n.reduce((x, y) => x + y), o = s >= c; A.step(`${t} minutes: ${s} cars. ${o ? 'Enough, try less time.' : 'Not enough.'}`, A.arr('ranks', R), A.arr('cars repaired', n, { hl: Object.fromEntries(n.map((x, i) => [i, x ? 'ok' : ''])) }), A.vars({ low: l, high: h })); if (o) h = t; else l = t + 1; } A.step(`${l} minutes.`, A.text('Result', l, 'ok'));
}
A.scenario('Four mechanics', '10 cars', () => run([4, 2, 3, 1], 10));
A.scenario('Three mechanics', '6 cars', () => run([5, 1, 8], 6));
""",
        ),
    ],
)
