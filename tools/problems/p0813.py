"""813. Largest Sum of Averages"""

PROBLEM = dict(
    num=813,
    slug='largest-sum-of-averages',
    title='Largest Sum of Averages',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
Split the array into at most `k` neighbouring, non-empty parts. The score is the sum of the averages of all parts. Return the largest score.

**Example**
```
[9,1,2,3,9], k = 3     → 20.0   (9 + 2 + 9)
[1,2,3,4,5,6,7], k = 4 → 20.5
```

**Constraints**
* `1 <= k <= n <= 100`
""",
    test=r"""
static SumOfAverages solution;

TEST(examples) {
    expectNear(20.0, solution.largestSumOfAverages({9, 1, 2, 3, 9}, 3), 1e-6);
    expectNear(20.5, solution.largestSumOfAverages({1, 2, 3, 4, 5, 6, 7}, 4), 1e-6);
    expectNear(4.0, solution.largestSumOfAverages({4}, 1), 1e-6);
}
""",
    versions=[
        dict(
            name='Try all splits',
            idea='Choose the end of the first part, then split the rest.',
            approach=r"""
**Recursion.** The same suffixes are solved again and again, so this only works for short arrays.

* Time: **O(2^n)** — all ways to set the borders.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class SumOfAverages {
public:
    double largestSumOfAverages(const std::vector<int>& nums, int k) { return split(nums, 0, k); }

private:
    double split(const std::vector<int>& nums, int from, int k) {
        if (from == std::ssize(nums)) return 0;
        if (k == 0) return -std::numeric_limits<double>::infinity();
        double best = 0, sum = 0;
        for (int to = from; to < std::ssize(nums); ++to) {
            sum += nums[to];
            best = std::max(best, sum / (to - from + 1) + split(nums, to + 1, k - 1));
        }
        return best;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a, k) {
  const f = x => +x.toFixed(2), C = []; let b = 0; A.step(`Try all ways with at most ${k} parts.`, A.arr('nums', a)); const g = (s, S) => { if (s === a.length) { const v = S.reduce((x, y) => x + y, 0), o = v > b; b = Math.max(b, v); A.step(`${S.map(f).join(' + ')} = ${f(v)}${o ? ', the best so far' : ''}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((_, i) => [i, ['ok', 'alt', 'cur'][C.filter(c => c <= i).length % 3]])) }), A.vars({ best: f(b) })); return; } if (S.length === k) return; let t = 0; for (let e = s; e < a.length; e++) { t += a[e]; C.push(e + 1); g(e + 1, [...S, t / (e - s + 1)]); C.pop(); } }; g(0, []); A.step(`Largest score ${f(b)}.`, A.text('Result', f(b), 'ok'));
}
A.scenario('Large numbers at the ends', 'k = 3', () => run([9, 1, 2, 3, 9], 3));
""",
        ),
        dict(
            name='One more part per round',
            idea='The best score of a prefix with p parts ends with one last part; try all its beginnings.',
            approach=r"""
**DP over prefixes.** `best[i]` is the largest score of the first `i` numbers with the current number of parts. With one more part, the last part begins at some `j`: `best[j] + average(j … i)`. Prefix sums give the average at once. Going from long to short prefixes, one array is enough. More parts never reduce the score, so exactly `k` parts are optimal.

* Time: **O(k · n²)** — for each number of parts, all pairs of `i` and `j`.
* Space: **O(n)** — prefix sums and one row.
""",
            code=r"""
class SumOfAverages {
public:
    double largestSumOfAverages(const std::vector<int>& nums, int k) {
        int n = std::ssize(nums);
        std::vector<int> prefix(n + 1);
        std::vector<double> best(n + 1);
        for (int i = 1; i <= n; ++i) {
            prefix[i] = prefix[i - 1] + nums[i - 1];
            best[i] = static_cast<double>(prefix[i]) / i;
        }
        for (int parts = 2; parts <= k; ++parts)
            for (int i = n; i >= parts; --i)
                for (int j = parts - 1; j < i; ++j)
                    best[i] = std::max(best[i], best[j] + static_cast<double>(prefix[i] - prefix[j]) / (i - j));
        return best[n];
    }
};
""",
            trace=r"""
function run(a, k) {
  const n = a.length, f = x => +x.toFixed(2), P = [0], B = [0]; a.forEach((x, i) => { P.push(P[i] + x); B.push(P[i + 1] / (i + 1)); }); A.step('Prefix sums give the average of every part.', A.arr('nums', a), A.arr('prefix', P)); A.step('With one part, the score is the average of the prefix.', A.arr('best, 1 part', B.map(f))); for (let p = 2; p <= k; p++) for (let i = n; i >= p; i--) { let w = -1; for (let j = p - 1; j < i; j++) { const v = B[j] + (P[i] - P[j]) / (i - j); if (v > B[i] + 1e-9) { B[i] = v; w = j; } } A.step(w >= 0 ? `First ${i} numbers with ${p} parts: the last part begins at ${w}, score ${f(B[i])}.` : `First ${i} numbers with ${p} parts: no improvement.`, A.arr('nums', a, w >= 0 ? { range: [w, i - 1] } : {}), A.arr(`best, ${p} parts`, B.map(f), { hl: { [i]: 'ok', [w]: 'alt' } })); } A.step(`Largest score ${f(B[n])}.`, A.text('Result', f(B[n]), 'ok'));
}
A.scenario('Large numbers at the ends', 'k = 3', () => run([9, 1, 2, 3, 9], 3));
A.scenario('Ascending numbers', 'k = 4', () => run([1, 2, 3, 4, 5, 6, 7], 4));
""",
        ),
    ],
)
