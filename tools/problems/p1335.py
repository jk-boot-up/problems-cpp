"""1335. Minimum Difficulty of a Job Schedule"""

PROBLEM = dict(
    num=1335,
    slug='minimum-difficulty-of-a-job-schedule',
    title='Minimum Difficulty of a Job Schedule',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
Jobs must be done in order, with at least one job on each of `d` days. A day is as hard as its hardest job. Return the smallest sum over all days, or -1 if there are fewer jobs than days.

**Example**
```
[6,5,4,3,2,1], d = 2 → 7
[9,9,9], d = 4       → -1
[1,1,1], d = 3       → 3
```

**Constraints**
* `1 <= jobDifficulty.length <= 300`, `1 <= d <= 10`
""",
    test=r"""
static JobScheduleDifficulty solution;

TEST(examples) {
    expectEqual(7, solution.minDifficulty({6, 5, 4, 3, 2, 1}, 2));
    expectEqual(-1, solution.minDifficulty({9, 9, 9}, 4));
    expectEqual(3, solution.minDifficulty({1, 1, 1}, 3));
    expectEqual(843, solution.minDifficulty({11, 111, 22, 222, 33, 333, 44, 444}, 6));
    expectEqual(15, solution.minDifficulty({7, 1, 7, 1, 7, 1}, 3));
    expectEqual(5, solution.minDifficulty({5}, 1));
}
""",
    versions=[
        dict(
            name='Memoless recursion',
            idea='Choose where the first day ends and solve the rest.',
            approach=r"""
**Try every split.** `best(i, d)` puts jobs `i..j` on the first day, for each possible `j`, and adds the result for the rest with `d - 1` days.

* Time: **O(C(n, d))** — all ways to cut the jobs into `d` days, up to 2^n.
* Space: **O(d)** — recursion depth.
""",
            code=r"""
class JobScheduleDifficulty {
public:
    int minDifficulty(const std::vector<int>& jobDifficulty, int d) {
        return std::ssize(jobDifficulty) < d ? -1 : best(jobDifficulty, 0, d);
    }

private:
    int best(const std::vector<int>& jobs, int i, int d) {
        int hardest = 0, best = INT_MAX;
        for (int j = i; j <= std::ssize(jobs) - d; ++j) {
            hardest = std::max(hardest, jobs[j]);
            if (d > 1) best = std::min(best, hardest + this->best(jobs, j + 1, d - 1));
        }
        return d == 1 ? hardest : best;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a, d) {
  let b = Infinity; A.step(`Cut the jobs into ${d} days in every possible way.`, A.arr('jobs', a)); (function f(i, k, c) { if (k === 1) { const p = [...c, a.length], s = p.map((e, q) => Math.max(...a.slice(q ? p[q - 1] : 0, e))), t = s.reduce((x, y) => x + y), w = t < b; if (w) b = t; const hl = {}; p.forEach((e, q) => { for (let z = q ? p[q - 1] : 0; z < e; z++) hl[z] = ['sel', 'alt', 'cur', 'ok'][q % 4]; }); A.step(`Days ${s.join(' + ')} = ${t}${w ? ', new best' : ''}.`, A.arr('jobs', a, { hl }), A.vars({ best: b })); return; } for (let j = i + 1; j <= a.length - k + 1; j++) f(j, k - 1, [...c, j]); })(0, d, []); A.step(`Smallest total difficulty: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Up and down', '[3,1,4,2,5], d = 3', () => run([3, 1, 4, 2, 5], 3));
""",
        ),
        dict(
            name='DP over the last day',
            idea='For each day and last job, try every first job of that day.',
            approach=r"""
**Table by days.** `best[j]` for `t` days is the minimum over the start `i` of the last day: the best for the jobs before `i` in `t - 1` days plus the hardest job in `i..j`. Moving `i` to the left updates the hardest job at once.

* Time: **O(d · n²)** — each day, end and start.
* Space: **O(n)** — one row.
""",
            code=r"""
class JobScheduleDifficulty {
public:
    int minDifficulty(const std::vector<int>& jobDifficulty, int d) {
        int n = std::ssize(jobDifficulty), none = 1'000'000;
        if (n < d) return -1;
        std::vector<int> best(n + 1, none);
        // best[j]: the first j jobs
        best[0] = 0;
        for (int day = 1; day <= d; ++day) {
            for (int j = n; j >= 0; --j) {
                int hardest = 0, b = none;
                for (int i = j; i >= day; --i) {
                    hardest = std::max(hardest, jobDifficulty[i - 1]);
                    b = std::min(b, best[i - 1] + hardest);
                }
                best[j] = b;
            }
        }
        return best[n];
    }
};
""",
            tc='n3',
            sc='n',
            trace=r"""
function run(a, d) {
  const n = a.length; let b = [0, ...a.map(() => 1e6)]; const sh = r => r.map(x => (x >= 1e6 ? '–' : x)); A.step('best[j] is the smallest sum for the first j jobs.', A.arr('jobs', a), A.arr('best for 0 days', sh(b))); for (let t = 1; t <= d; t++) { const x = new Array(n + 1).fill(1e6); for (let j = t; j <= n; j++) { let h = 0, s = 0; for (let i = j; i >= t; i--) { h = Math.max(h, a[i - 1]); if (b[i - 1] + h < x[j]) { x[j] = b[i - 1] + h; s = i - 1; } } A.step(`${t} day${t > 1 ? 's' : ''}, ${j} job${j > 1 ? 's' : ''}: the last day best starts at job ${s}, total ${x[j]}.`, A.arr('jobs', a, { range: [s, j - 1] }), A.arr(`best for ${t} day${t > 1 ? 's' : ''}`, sh(x), { hl: { [j]: 'ok' } })); } b = x; } A.step(`Smallest total difficulty: ${b[n]}.`, A.text('Result', b[n], 'ok'));
}
A.scenario('Up and down', '[3,1,4,2,5], d = 3', () => run([3, 1, 4, 2, 5], 3));
""",
        ),
        dict(
            name='DP with a monotonic stack',
            idea="When the last day's hardest job stays the same, extending the day costs nothing; a harder job merges the groups on a stack.",
            approach=r"""
**One row per day.** `next[j]` is the best sum if today ends with job `j`. Either today has only job `j`, or it also includes earlier ones. The stack holds jobs with falling difficulty. If job `j` is harder than the job `i` on top, a day ending at `i` can be extended to `j` for `job[j] - job[i]` more; if the job on top is harder, extending to `j` is free.

* Time: **O(n · d)** — each job is pushed and popped once per day.
* Space: **O(n)** — rows and stack.
""",
            code=r"""
class JobScheduleDifficulty {
public:
    int minDifficulty(const std::vector<int>& jobDifficulty, int d) {
        int n = std::ssize(jobDifficulty);
        if (n < d) return -1;
        std::vector<int> best(n);
        std::vector<int> stack(n);
        std::fill(best.begin(), best.end(), 1'000'000);
        for (int day = 0; day < d; ++day) {
            std::vector<int> next(n);
            int top = -1;
            for (int j = day; j < n; ++j) {
                next[j] = (j == 0 ? 0 : best[j - 1]) + jobDifficulty[j];
                if (day > 0 && j == 0) next[j] = 1'000'000;
                while (top >= 0 && jobDifficulty[stack[top]] <= jobDifficulty[j]) {
                    int i = stack[top--];
                    next[j] = std::min(next[j], next[i] - jobDifficulty[i] + jobDifficulty[j]);
                }
                if (top >= 0) next[j] = std::min(next[j], next[stack[top]]);
                stack[++top] = j;
            }
            best = next;
            for (int j = 0; j < day; ++j) best[j] = 1'000'000;
            if (day == 0)
                for (int j = 1; j < n; ++j) best[j] = std::max(best[j - 1], jobDifficulty[j]);
        }
        return best[n - 1];
    }
};
""",
            trace=r"""
function run(a, d) {
  const n = a.length; let b = a.map((_, j) => Math.max(...a.slice(0, j + 1))); const sh = r => r.map(x => (x >= 1e6 ? '–' : x)); A.step('With a single day, the cost is the hardest job so far.', A.arr('jobs', a), A.arr('best for 1 day', b)); for (let t = 2; t <= d; t++) { const x = a.map(() => 1e6), st = []; for (let j = t - 1; j < n; j++) { x[j] = b[j - 1] + a[j]; let s = `job ${j} alone on the last day costs ${b[j - 1]} + ${a[j]} = ${x[j]}`; while (st.length && a[st.at(-1)] <= a[j]) { const i = st.pop(), c = x[i] - a[i] + a[j]; s += `; starting with the day that ended at ${i}: ${c}`; x[j] = Math.min(x[j], c); } if (st.length) { s += `; joining the harder job ${st.at(-1)}: ${x[st.at(-1)]}`; x[j] = Math.min(x[j], x[st.at(-1)]); } st.push(j); A.step(`${t} days, up to job ${j}: ${s}. Best ${x[j]}.`, A.arr('jobs', a, { hl: { ...Object.fromEntries(st.map(i => [i, 'sel'])), [j]: 'cur' } }), A.arr(`best for ${t - 1} day${t > 2 ? 's' : ''}`, sh(b), { hl: { [j - 1]: 'alt' } }), A.arr(`best for ${t} days`, sh(x), { hl: { [j]: 'ok' } })); } b = x; } A.step(`Smallest total difficulty: ${b[n - 1]}.`, A.text('Result', b[n - 1], 'ok'));
}
A.scenario('Falling difficulty', '[6,5,4,3,2,1], d = 2', () => run([6, 5, 4, 3, 2, 1], 2));
A.scenario('Up and down', '[3,1,4,2,5], d = 3', () => run([3, 1, 4, 2, 5], 3));
""",
        ),
    ],
)
