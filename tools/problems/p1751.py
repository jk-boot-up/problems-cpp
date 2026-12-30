"""1751. Maximum Number of Events That Can Be Attended II"""

PROBLEM = dict(
    num=1751,
    slug='maximum-number-of-events-that-can-be-attended-ii',
    title='Maximum Number of Events That Can Be Attended II',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
`events[i] = [start, end, value]`, with both days included. Attend at most `k` events, completely and without overlap (not even on a single day). Return the largest total value.

**Example**
```
[[1,2,4],[3,4,3],[2,3,1]], k = 2        → 7
[[1,2,4],[3,4,3],[2,3,10]], k = 2       → 10
[[1,1,1],[2,2,2],[3,3,3],[4,4,4]], k = 3 → 9
```

**Constraints**
* `k * events.length <= 10^6`
""",
    test=r"""
static EventsByValue solution;

TEST(examples) {
    expectEqual(7, solution.maxValue({{1, 2, 4}, {3, 4, 3}, {2, 3, 1}}, 2));
    expectEqual(10, solution.maxValue({{1, 2, 4}, {3, 4, 3}, {2, 3, 10}}, 2));
    expectEqual(9, solution.maxValue({{1, 1, 1}, {2, 2, 2}, {3, 3, 3}, {4, 4, 4}}, 3));
    expectEqual(5, solution.maxValue({{1, 3, 5}, {3, 5, 4}}, 2));
}
""",
    versions=[
        dict(
            name='Take or skip without memory',
            idea='Decide for each event in order of its start.',
            approach=r"""
**Recursion.** Either skip the event, or take it if it starts after the last attended one ended and there are events left to choose.

* Time: **O(2^n)** — two choices per event.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class EventsByValue {
public:
    int maxValue(const std::vector<std::vector<int>>& events, int k) {
        std::vector<std::vector<int>> e = events;
        std::stable_sort(e.begin(), e.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        return best(e, 0, 0, k);
    }

private:
    int best(const std::vector<std::vector<int>>& e, int i, int busyUntil, int k) {
        if (i == std::ssize(e) || k == 0) return 0;
        int skip = best(e, i + 1, busyUntil, k);
        if (e[i][0] <= busyUntil) return skip;
        return std::max(skip, e[i][2] + best(e, i + 1, e[i][1], k - 1));
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(E, k) {
  const e = E.slice().sort((a, b) => a[0] - b[0]), L = e.map(x => `days ${x[0]}–${x[1]}: ${x[2]}`); let b = 0; A.step('Sort by the start day and decide for each event.', A.arr('events', L, { noIdx: true })); (function f(i, u, c) { if (i === e.length || c.length === k) { const t = c.reduce((s, j) => s + e[j][2], 0), w = t > b; b = Math.max(b, t); A.step(`${c.length ? `Attend ${c.map(j => `event ${j}`).join(', ')}` : 'Attend nothing'}: ${t}${w ? ', new best' : ''}.`, A.arr('events', L, { noIdx: true, hl: Object.fromEntries(c.map(j => [j, w ? 'ok' : 'cur'])) }), A.vars({ best: b })); return; } if (e[i][0] > u) f(i + 1, e[i][1], [...c, i]); f(i + 1, u, c); })(0, 0, []); A.step(`Largest value: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One valuable event', 'k = 2', () => run([[1, 2, 4], [3, 4, 3], [2, 3, 10]], 2));
""",
        ),
        dict(
            name='Sort by end day, binary search',
            idea='For each event, choose between skipping it and adding it to the best plan that ends before it starts.',
            approach=r"""
**Rows by number of events.** Sort by end day. `best[i]` for `j` events over the first `i` events is the maximum of `best[i - 1]` and `value + row(j - 1)[p]`, where `p` is the number of events that end before this one starts. Find each `p` once by binary search.

* Time: **O(n log n + n · k)** — sorting and searching, then the table.
* Space: **O(n)** — two rows and `p`.
""",
            code=r"""
class EventsByValue {
public:
    int maxValue(const std::vector<std::vector<int>>& events, int k) {
        std::vector<std::vector<int>> e = events;
        std::stable_sort(e.begin(), e.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] < b[1]; });
        int n = std::ssize(e);
        std::vector<int> earlier(n);
        std::vector<int> row(n + 1);
        for (int i = 0; i < n; ++i) {
            int lo = 0, hi = i;
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if (e[mid][1] < e[i][0]) lo = mid + 1;
                else hi = mid;
            }
            earlier[i] = lo;
        }
        for (int j = 1; j <= k; ++j) {
            std::vector<int> next(n + 1);
            for (int i = 0; i < n; ++i) next[i + 1] = std::max(next[i], e[i][2] + row[earlier[i]]);
            row = std::move(next);
        }
        return row[n];
    }
};
""",
            trace=r"""
function run(E, k) {
  const e = E.slice().sort((a, b) => a[1] - b[1]), n = e.length, L = e.map(x => `days ${x[0]}–${x[1]}: ${x[2]}`), p = e.map(x => e.filter(y => y[1] < x[0]).length); let r = new Array(n + 1).fill(0); A.step('Sort by the end day.', A.arr('events', L, { noIdx: true })); A.step('For each event, count the events that end before it starts.', A.arr('events', L, { noIdx: true }), A.arr('earlier', p)); for (let j = 1; j <= k; j++) { const x = [0]; for (let i = 0; i < n; i++) { const t = e[i][2] + r[p[i]], w = t > x[i]; x.push(Math.max(x[i], t)); A.step(`At most ${j} event${j > 1 ? 's' : ''}, event ${i}: ${e[i][2]} + ${r[p[i]]} = ${t}, ${w ? 'better than' : 'not better than'} ${x[i]}.`, A.arr('events', L, { noIdx: true, hl: { [i]: w ? 'ok' : 'cur' } }), A.arr(`best with ${j - 1}`, r, { hl: { [p[i]]: 'alt' } }), A.arr(`best with ${j}`, x, { hl: { [i + 1]: 'cur' } })); } r = x; } A.step(`Largest value: ${r[n]}.`, A.text('Result', r[n], 'ok'));
}
A.scenario('One valuable event', 'k = 2', () => run([[1, 2, 4], [3, 4, 3], [2, 3, 10]], 2));
A.scenario('Two events together', 'k = 2', () => run([[1, 2, 4], [3, 4, 3], [2, 3, 1]], 2));
""",
        ),
    ],
)
