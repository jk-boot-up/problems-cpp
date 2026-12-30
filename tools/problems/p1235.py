"""1235. Maximum Profit in Job Scheduling"""

PROBLEM = dict(
    num=1235,
    slug='maximum-profit-in-job-scheduling',
    title='Maximum Profit in Job Scheduling',
    diff='Hard',
    topic='Dynamic Programming',
    spec=r"""
Job `i` runs from `startTime[i]` to `endTime[i]` and pays `profit[i]`. Choose jobs that do not overlap (one may start exactly when another
ends) and return the maximum total profit.

**Example**
```
start = [1,2,3,3],   end = [3,4,5,6],    profit = [50,10,40,70]       → 120
start = [1,2,3,4,6], end = [3,5,10,6,9], profit = [20,20,100,70,60]   → 150
start = [1,1,1],     end = [2,3,4],      profit = [5,6,4]             → 6
```

**Constraints**
* `1 <= n <= 5 * 10^4`, `1 <= start < end <= 10^9`
""",
    test=r"""
static JobScheduling solution;

TEST(examples) {
    expectEqual(120, solution.jobScheduling({1, 2, 3, 3}, {3, 4, 5, 6}, {50, 10, 40, 70}));
    expectEqual(150, solution.jobScheduling({1, 2, 3, 4, 6}, {3, 5, 10, 6, 9}, {20, 20, 100, 70, 60}));
    expectEqual(6, solution.jobScheduling({1, 1, 1}, {2, 3, 4}, {5, 6, 4}));
    expectEqual(7, solution.jobScheduling({1}, {9}, {7}));
}
""",
    versions=[
        dict(
            name='DP scanning earlier jobs',
            idea='Sort by start time and, for each job from the last backwards, scan forward for the next compatible job.',
            approach=r"""
**Best from here on.** After sorting by start time, `best[i]` is the most profit from jobs `i..n-1`. For each job walk forward until one starts
at or after its end, then compare taking it with skipping it.

* Time: **O(n²)** — the forward walk can cross all later jobs.
* Space: **O(n)** — order and table.
""",
            code=r"""
class JobScheduling {
public:
    int jobScheduling(const std::vector<int>& startTime, const std::vector<int>& endTime,
                      const std::vector<int>& profit) {
        int n = std::ssize(profit);
        std::vector<int> order(n);
        for (int i = 0; i < n; ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return startTime[a] < startTime[b]; });
        std::vector<int> best(n + 1);
        for (int i = n - 1; i >= 0; --i) {
            int next = i + 1;
            while (next < n && startTime[order[next]] < endTime[order[i]]) ++next;
            best[i] = std::max(best[i + 1], profit[order[i]] + best[next]);
        }
        return best[0];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s, e, p) {
  const jobs = s.map((x, i) => [x, e[i], p[i]]).sort((a, b) => a[0] - b[0]), n = jobs.length, best = new Array(n + 1).fill(0), lab = jobs.map(j => `${j[0]}–${j[1]}: $${j[2]}`);
  A.step('Sort by start time and work backwards. best[i] is the most profit from job i onwards.', A.arr('jobs', lab), A.arr('best', best));
  for (let i = n - 1; i >= 0; i--) { let k = i + 1; while (k < n && jobs[k][0] < jobs[i][1]) k++; best[i] = Math.max(best[i + 1], jobs[i][2] + best[k]); A.step(`Job ${lab[i]}: walk forward to ${k < n ? `job ${lab[k]}` : 'the end'}. Take ${jobs[i][2]} + ${best[k]}, or skip for ${best[i + 1]}.`, A.arr('jobs', lab, { hl: { [i]: 'cur', [k]: 'sel' } }), A.arr('best', best, { hl: { [i]: 'ok', [k]: 'sel' } })); }
  A.step(`Maximum profit: ${best[0]}.`, A.text('Result', best[0], 'ok'));
}
A.scenario('Two compatible jobs', 'profit [50,10,40,70]', () => run([1, 2, 3, 3], [3, 4, 5, 6], [50, 10, 40, 70]));
""",
        ),
        dict(
            name='DP with binary search',
            idea='Sort jobs by end time; each job either is skipped or adds its profit to the best result ending no later than its start.',
            approach=r"""
**Take it or leave it.** Sort by end time and let `dp[i]` be the best profit using the first `i` jobs. Skipping job `i` gives `dp[i - 1]`.
Taking it gives its profit plus `dp[j]`, where `j` is how many jobs end at or before its start. The end times are sorted, so binary search
finds `j`.

* Time: **O(n log n)** — sorting, then one binary search per job.
* Space: **O(n)** — the order and the table.
""",
            code=r"""
class JobScheduling {
public:
    int jobScheduling(const std::vector<int>& startTime, const std::vector<int>& endTime,
                      const std::vector<int>& profit) {
        int n = std::ssize(profit);
        std::vector<int> order(n);
        for (int i = 0; i < n; ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return endTime[a] < endTime[b]; });
        std::vector<int> ends(n);
        std::vector<int> dp(n + 1);
        for (int i = 0; i < n; ++i) ends[i] = endTime[order[i]];
        for (int i = 1; i <= n; ++i) {
            int job = order[i - 1], lo = 0, hi = i - 1;
            while (lo < hi) {
                // count jobs ending at or before this start
                int mid = std::midpoint(lo, hi);
                if (ends[mid] <= startTime[job]) lo = mid + 1;
                else hi = mid;
            }
            dp[i] = std::max(dp[i - 1], dp[lo] + profit[job]);
        }
        return dp[n];
    }
};
""",
            trace=r"""
function run(s, e, p) {
  const jobs = s.map((x, i) => [x, e[i], p[i]]).sort((a, b) => a[1] - b[1]), dp = [0], lab = jobs.map(j => `${j[0]}–${j[1]}: $${j[2]}`);
  A.step('Sort the jobs by end time.', A.arr('jobs', lab), A.arr('dp', dp));
  jobs.forEach((j, i) => {
    let k = 0; while (k < i && jobs[k][1] <= j[0]) k++;
    const take = dp[k] + j[2], skip = dp[i]; dp.push(Math.max(take, skip));
    A.step(`Job ${lab[i]}. ${k} earlier job${k === 1 ? ' ends' : 's end'} by time ${j[0]}. Take: ${dp[k]} + ${j[2]} = ${take}. Skip: ${skip}. Keep ${dp[i + 1]}.`, A.arr('jobs', lab, { hl: { [i]: 'cur', ...(k ? { [k - 1]: 'sel' } : {}) } }), A.arr('dp', dp, { hl: { [k]: 'sel', [i + 1]: 'ok' } }));
  });
  A.step(`Maximum profit: ${dp.at(-1)}.`, A.text('Result', dp.at(-1), 'ok'));
}
A.scenario('Two compatible jobs', 'profit [50,10,40,70]', () => run([1, 2, 3, 3], [3, 4, 5, 6], [50, 10, 40, 70]));
A.scenario('Five jobs', 'profit [20,20,100,70,60]', () => run([1, 2, 3, 4, 6], [3, 5, 10, 6, 9], [20, 20, 100, 70, 60]));
""",
        ),
    ],
)
