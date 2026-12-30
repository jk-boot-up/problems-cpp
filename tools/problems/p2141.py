"""2141. Maximum Running Time of N Computers"""

PROBLEM = dict(
    num=2141,
    slug='maximum-running-time-of-n-computers',
    title='Maximum Running Time of N Computers',
    diff='Hard',
    topic='Greedy',
    spec=r"""
`n` computers must run at the same time. Each needs one battery at any moment, and batteries can be swapped at whole minutes. `batteries[i]` lasts so many minutes in total. Return how many minutes all computers can run.

**Example**
```
n = 2, [3,3,3]   → 4
n = 2, [1,1,1,1] → 2
```

**Constraints**
* `1 <= n <= batteries.length <= 10^5`
""",
    test=r"""
static MaxRunningTime solution;

TEST(examples) {
    expectEqual(4LL, solution.maxRunTime(2, {3, 3, 3}));
    expectEqual(2LL, solution.maxRunTime(2, {1, 1, 1, 1}));
    expectEqual(8LL, solution.maxRunTime(3, {10, 10, 3, 5}));
    expectEqual(43LL, solution.maxRunTime(1, {10, 10, 3, 5, 15}));
    expectEqual(1000000000LL, solution.maxRunTime(1, {1000000000}));
}
""",
    versions=[
        dict(
            name='Binary search on the time',
            idea='A time t is possible if the batteries, each capped at t, provide n · t minutes.',
            approach=r"""
**Check a time.** No battery can be used longer than `t` minutes in `t` minutes, since it serves only one computer at once. If the capped sum is at least `n · t`, there is always a schedule. Longer times are harder, so search for the largest possible one.

* Time: **O(n log V)** — `V` is the largest possible time.
* Space: **O(1)**
""",
            code=r"""
class MaxRunningTime {
public:
    long long maxRunTime(int n, const std::vector<int>& batteries) {
        long long lo = 0, hi = 0;
        for (int b : batteries) hi += b;
        hi /= n;
        while (lo < hi) {
            long long mid = lo + (hi - lo + 1) / 2, usable = 0;
            for (int b : batteries) usable += std::min<long long>(b, mid);
            if (usable >= n * mid) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(n, b) {
  let l = 0, h = Math.floor(b.reduce((x, y) => x + y) / n); A.step(`Search the longest time. At most ${h} minutes.`, A.arr('batteries', b)); while (l < h) { const m = (l + h + 1) >> 1, u = b.map(x => Math.min(x, m)), s = u.reduce((x, y) => x + y), ok = s >= n * m; A.step(`${m} minutes: usable ${s}, needed ${n} × ${m} = ${n * m}. ${ok ? 'Possible.' : 'Not possible.'}`, A.arr('batteries', b), A.arr(`usable, at most ${m}`, u, { hl: Object.fromEntries(u.map((x, i) => [i, x < b[i] ? 'alt' : ''])) }), A.vars({ low: l, high: h })); if (ok) l = m; else h = m - 1; } A.step(`${l} minutes.`, A.text('Result', l, 'ok'));
}
A.scenario('One large battery', '3 computers', () => run(3, [10, 3, 5, 4]));
""",
        ),
        dict(
            name='Set aside batteries that are too large',
            idea='A battery above the average can serve one computer all the time; the rest share evenly.',
            approach=r"""
**Compare with the average.** The time cannot exceed `sum / n`. If the largest battery lasts longer than this, it cannot be used up: give it to one computer for good, and solve the rest with `n - 1` computers. Once the largest is not above the average, the energy can be divided completely.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class MaxRunningTime {
public:
    long long maxRunTime(int n, std::vector<int> batteries) {
        std::sort(batteries.begin(), batteries.end());
        long long sum = 0;
        for (int b : batteries) sum += b;
        for (int i = std::ssize(batteries) - 1; batteries[i] > sum / n; --i) {
            sum -= batteries[i];
            --n;
        }
        return sum / n;
    }
};
""",
            trace=r"""
function run(n, b) {
  b = b.slice().sort((x, y) => x - y); let s = b.reduce((x, y) => x + y), i = b.length - 1; const D = {}; A.step('Sort the batteries.', A.arr('batteries', b), A.vars({ sum: s, computers: n })); while (true) { const a = Math.floor(s / n), big = b[i] > a; A.step(`${s} minutes for ${n} computer${n > 1 ? 's' : ''}: at most ${a} each. The largest battery has ${b[i]}: ${big ? 'more than it can use' : 'it can be used up'}.`, A.arr('batteries', b, { hl: { ...D, [i]: big ? 'cur' : 'ok' } }), A.vars({ sum: s, computers: n })); if (!big) break; D[i] = 'sel'; s -= b[i--]; n--; A.step('Give it to one computer for good.', A.arr('batteries', b, { hl: D }), A.vars({ sum: s, computers: n })); } A.step(`${Math.floor(s / n)} minutes.`, A.text('Result', Math.floor(s / n), 'ok'));
}
A.scenario('One large battery', '3 computers', () => run(3, [10, 3, 5, 4]));
A.scenario('Equal batteries', '2 computers', () => run(2, [3, 3, 3]));
""",
        ),
    ],
)
