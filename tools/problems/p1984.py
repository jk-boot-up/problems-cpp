"""1984. Minimum Difference Between Highest and Lowest of K Scores"""

PROBLEM = dict(
    num=1984,
    slug='minimum-difference-between-highest-and-lowest-of-k-scores',
    title='Minimum Difference Between Highest and Lowest of K Scores',
    diff='Easy',
    topic='Sliding Window',
    spec=r"""
Choose `k` scores so that the difference between the highest and the lowest of them is as small as possible. Return this difference.

**Example**
```
[90], k = 1      → 0
[9,4,1,7], k = 2 → 2
```

**Constraints**
* `1 <= k <= n <= 1000`
""",
    test=r"""
static MinimumScoreDifference solution;

TEST(examples) {
    expectEqual(0, solution.minimumDifference({90}, 1));
    expectEqual(2, solution.minimumDifference({9, 4, 1, 7}, 2));
    expectEqual(5, solution.minimumDifference({9, 4, 1, 7}, 3));
}
""",
    versions=[
        dict(
            name='Try all lowest and highest scores',
            idea='For each pair of scores, count how many scores lie between them.',
            approach=r"""
**Brute force without sorting.** A range from `low` to `high` is possible if at least `k` scores lie in it. The smallest possible range is the answer.

* Time: **O(n³)** — all pairs, each with one counting pass.
* Space: **O(1)**
""",
            code=r"""
class MinimumScoreDifference {
public:
    int minimumDifference(const std::vector<int>& nums, int k) {
        int best = INT_MAX;
        for (int low : nums) {
            for (int high : nums) {
                if (high < low || high - low >= best) continue;
                int inside = 0;
                for (int x : nums)
                    if (low <= x && x <= high) ++inside;
                if (inside >= k) best = high - low;
            }
        }
        return best;
    }
};
""",
            tc='n3',
            sc='1',
            trace=r"""
function run(a, k) {
  let b = Infinity; A.step(`Search the smallest range with ${k} scores.`, A.arr('nums', a)); a.forEach((l, i) => a.forEach((h, j) => { if (h < l || h - l >= b) return; const I = a.flatMap((x, q) => (l <= x && x <= h ? [q] : [])), o = I.length >= k; if (o) b = h - l; A.step(`${l} to ${h}: ${I.length} score${I.length === 1 ? '' : 's'}${o ? `, difference ${h - l}` : ', too few'}.`, A.arr('nums', a, { hl: { ...Object.fromEntries(I.map(q => [q, o ? 'ok' : 'bad'])) } }), A.vars({ low: l, high: h, best: b === Infinity ? '–' : b })); })); A.step(`Smallest difference: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Pairs', 'k = 2', () => run([9, 4, 1, 7], 2));
A.scenario('Groups of three', 'k = 3', () => run([9, 4, 1, 7], 3));
""",
        ),
        dict(
            name='Neighbours in sorted order',
            idea='The best group of k scores stands together in the sorted array.',
            approach=r"""
**Window of fixed size.** With the lowest and the highest score fixed, any scores between them can be used for free. So it suffices to look at `k` neighbours in sorted order: last minus first.

* Time: **O(n log n)** — sorting; then one pass.
* Space: **O(n)** — the sorted copy.
""",
            code=r"""
class MinimumScoreDifference {
public:
    int minimumDifference(const std::vector<int>& nums, int k) {
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        int best = INT_MAX;
        for (int i = k - 1; i < std::ssize(sorted); ++i) best = std::min(best, sorted[i] - sorted[i - k + 1]);
        return best;
    }
};
""",
            trace=r"""
function run(a, k) {
  A.step(`Choose ${k} scores.`, A.arr('nums', a)); const s = a.slice().sort((x, y) => x - y); let b = Infinity; A.step('Sort them.', A.arr('sorted', s)); for (let i = k - 1; i < s.length; i++) { const d = s[i] - s[i - k + 1]; b = Math.min(b, d); A.step(`${s[i]} − ${s[i - k + 1]} = ${d}.`, A.arr('sorted', s, { range: [i - k + 1, i], hl: { [i]: d === b ? 'ok' : 'cur', [i - k + 1]: d === b ? 'ok' : 'cur' } }), A.vars({ best: b })); } A.step(`Smallest difference: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Pairs', 'k = 2', () => run([9, 4, 1, 7], 2));
A.scenario('Groups of three', 'k = 3', () => run([87, 60, 92, 75, 63, 90], 3));
""",
        ),
    ],
)
