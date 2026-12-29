"""983. Minimum Cost For Tickets"""

PROBLEM = dict(
    num=983,
    slug='minimum-cost-for-tickets',
    title='Minimum Cost For Tickets',
    diff='Medium',
    topic='1D DP',
    spec=r"""
You travel on the given `days` of a year (1 to 365, increasing). A 1-day, 7-day and 30-day pass cost `costs[0]`, `costs[1]` and `costs[2]`. Return the minimum cost to cover all days.

**Example**
```
days = [1,4,6,7,8,20], costs = [2,7,15]                  → 11
days = [1,2,3,4,5,6,7,8,9,10,30,31], costs = [2,7,15]    → 17
```

**Constraints**
* `1 <= days.length <= 365`
""",
    test=r"""
static MinCostForTickets solution;

TEST(examples) {
    expectEqual(11, solution.mincostTickets({1, 4, 6, 7, 8, 20}, {2, 7, 15}));
    expectEqual(17, solution.mincostTickets({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 30, 31}, {2, 7, 15}));
    expectEqual(2, solution.mincostTickets({5}, {2, 7, 15}));
    expectEqual(2, solution.mincostTickets({1, 2, 3, 300}, {9, 2, 1}));
}
""",
    versions=[
        dict(
            name='Recursion over the next pass',
            idea='At the first uncovered day, try all three passes and recurse.',
            approach=r"""
**Try every pass.** From travel day `i`, buy each pass, skip the days it covers and solve the rest. Without a cache the same suffix is solved again and again.

* Time: **O(3^n)** — three choices per travel day.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class MinCostForTickets {
    inline static const std::vector<int> LENGTH = {1, 7, 30};

public:
    int mincostTickets(const std::vector<int>& days, const std::vector<int>& costs) { return from(days, costs, 0); }

private:
    int from(const std::vector<int>& days, const std::vector<int>& costs, int i) {
        if (i == std::ssize(days)) return 0;
        int best = INT_MAX;
        for (int k = 0; k < 3; ++k) {
            int j = i;
            while (j < std::ssize(days) && days[j] < days[i] + LENGTH[k]) ++j;
            best = std::min(best, costs[k] + from(days, costs, j));
        }
        return best;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(days, costs) {
  const L = [1, 7, 30]; let calls = 0; A.step('From the first uncovered day, try each pass.', A.arr('travel days', days));
  const f = i => { calls++; if (i === days.length) return 0; const o = L.map((l, k) => { let j = i; while (j < days.length && days[j] < days[i] + l) j++; return costs[k] + f(j); }), r = Math.min(...o); A.step(`From day ${days[i]}: ${o.map((c, k) => `${L[k]}-day ${c}`).join(', ')}. Minimum ${r}.`, A.arr('travel days', days, { range: [i, days.length - 1], hl: { [i]: 'cur' } }), A.vars({ 'calls so far': calls })); return r; };
  const r = f(0); A.step(`Minimum cost ${r}, after ${calls} calls.`, A.text('Result', r, 'ok'));
}
A.scenario('Four trips', '[1,4,6,20]', () => run([1, 4, 6, 20], [2, 7, 15]));
""",
        ),
        dict(
            name='DP over travel days',
            idea='The last pass covers a stretch of days; for each pass length, add its price to the best cost before that stretch.',
            approach=r"""
**Which pass covers the last day?** Let `dp[i]` be the cost of the first `i` travel days. If a pass of `d` days ends at day `days[i-1]`, everything after `days[i-1] - d` is covered. Three pointers,
one per pass, track the first covered day; they only move forward.

* Time: **O(n)** — each pointer passes the days once.
* Space: **O(n)** — the table.
""",
            code=r"""
class MinCostForTickets {
public:
    int mincostTickets(const std::vector<int>& days, const std::vector<int>& costs) {
        std::vector<int> length = {1, 7, 30};
        std::vector<int> from(3);
        std::vector<int> dp(days.size() + 1);
        for (int i = 1; i <= std::ssize(days); ++i) {
            dp[i] = INT_MAX;
            for (int k = 0; k < 3; ++k) {
                while (days[from[k]] <= days[i - 1] - length[k]) ++from[k];
                dp[i] = std::min(dp[i], dp[from[k]] + costs[k]);
            }
        }
        return dp[std::ssize(days)];
    }
};
""",
            trace=r"""
function run(days, costs) {
  const L = [1, 7, 30], dp = [0]; A.step(`Passes: 1 day $${costs[0]}, 7 days $${costs[1]}, 30 days $${costs[2]}.`, A.arr('travel days', days), A.arr('dp', dp));
  days.forEach((d, i) => { const o = L.map((l, k) => { let j = 0; while (days[j] <= d - l) j++; return { j, c: dp[j] + costs[k] }; }), b = o.reduce((x, y, k) => y.c < o[x].c ? k : x, 0); dp.push(o[b].c); A.step(`Day ${d}: ${o.map((x, k) => `${L[k]}-day ${dp[x.j]} + ${costs[k]} = ${x.c}`).join('; ')}. The ${L[b]}-day pass is best.`, A.arr('travel days', days, { range: [o[b].j, i], hl: { [i]: 'cur' } }), A.arr('dp', dp, { hl: { [o[b].j]: 'sel', [i + 1]: 'ok' } })); });
  A.step(`Minimum cost: ${dp.at(-1)}.`, A.text('Result', dp.at(-1), 'ok'));
}
A.scenario('Six trips', '[1,4,6,7,8,20]', () => run([1, 4, 6, 7, 8, 20], [2, 7, 15]));
A.scenario('A busy month', '12 trips', () => run([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 30, 31], [2, 7, 15]));
""",
        ),
    ],
)
