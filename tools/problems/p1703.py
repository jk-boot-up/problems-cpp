"""1703. Minimum Adjacent Swaps for K Consecutive Ones"""

PROBLEM = dict(
    num=1703,
    slug='minimum-adjacent-swaps-for-k-consecutive-ones',
    title='Minimum Adjacent Swaps for K Consecutive Ones',
    diff='Hard',
    topic='Sliding Window',
    spec=r"""
`nums` contains only 0 and 1. A move swaps two neighbours. Return the fewest moves so that `k` ones stand next to each other.

**Example**
```
[1,0,0,1,0,1], k = 2     → 1
[1,0,0,0,0,0,1,1], k = 3 → 5
[1,1,0,1], k = 2         → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= k <= number of ones`
""",
    test=r"""
static ConsecutiveOnes solution;

TEST(examples) {
    expectEqual(1, solution.minMoves({1, 0, 0, 1, 0, 1}, 2));
    expectEqual(5, solution.minMoves({1, 0, 0, 0, 0, 0, 1, 1}, 3));
    expectEqual(0, solution.minMoves({1, 1, 0, 1}, 2));
    expectEqual(0, solution.minMoves({0, 1}, 1));
    expectEqual(4, solution.minMoves({1, 0, 1, 0, 1, 0, 1}, 4));
}
""",
    versions=[
        dict(
            name='Add up every window',
            idea='For each group of k neighbouring ones, add the distances to the middle one.',
            approach=r"""
**Without prefix sums.** The middle one stays; the others move next to it. A one that is `d` ranks away saves `d` steps, because its target is `d` cells from the middle.

* Time: **O(n · k)** — `k` distances per window.
* Space: **O(n)** — the positions.
""",
            code=r"""
class ConsecutiveOnes {
public:
    int minMoves(const std::vector<int>& nums, int k) {
        std::vector<int> at;
        for (int i = 0; i < std::ssize(nums); ++i)
            if (nums[i] == 1) at.push_back(i);
        int best = INT_MAX;
        for (int i = 0; i + k <= std::ssize(at); ++i) {
            int mid = i + k / 2, cost = 0;
            for (int j = i; j < i + k; ++j) cost += std::abs(at[j] - at[mid]) - std::abs(j - mid);
            best = std::min(best, cost);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, k) {
  const p = a.flatMap((x, i) => (x ? [i] : [])); let b = Infinity; A.step('Positions of the ones.', A.arr('nums', a), A.arr('position', p)); for (let i = 0; i + k <= p.length; i++) { const m = i + (k >> 1), c = p.slice(i, i + k).map((x, j) => Math.abs(x - p[m]) - Math.abs(i + j - m)), s = c.reduce((x, y) => x + y), r = a.slice(); p.slice(i, i + k).forEach(j => (r[j] = 0)); for (let j = 0; j < k; j++) r[p[m] - m + i + j] = 1; b = Math.min(b, s); A.step(`Gather ones ${i} to ${i + k - 1} around index ${p[m]}: ${c.join(' + ')} = ${s}.`, A.arr('nums', a, { hl: { ...Object.fromEntries(p.slice(i, i + k).map(j => [j, 'cur'])), [p[m]]: 'ok' } }), A.arr('afterwards', r, { range: [p[m] - m + i, p[m] - m + i + k - 1] }), A.vars({ best: b })); } A.step(`${b} move${b === 1 ? '' : 's'}.`, A.text('Result', b, 'ok'));
}
A.scenario('Three of five ones', 'k = 3', () => run([1, 0, 0, 1, 0, 1, 1, 0, 0, 1], 3));
""",
        ),
        dict(
            name='Median with prefix sums',
            idea='Subtract from each position its rank; then all ones must move to the same place, best to the median.',
            approach=r"""
**Remove the offsets.** The chosen ones are neighbours in the list of positions `p`. Their targets are `t, t + 1, t + 2, …`, so with `q[i] = p[i] - i` all have to reach the same value. The sum of distances is smallest at the median. Prefix sums over `q` give the cost of each window in constant time: sum on the right minus sum on the left, corrected by the median if `k` is even.

* Time: **O(n)** — one pass for `q`, one over the windows.
* Space: **O(n)** — prefix sums.
""",
            code=r"""
class ConsecutiveOnes {
public:
    int minMoves(const std::vector<int>& nums, int k) {
        std::vector<int> q;
        for (int i = 0; i < std::ssize(nums); ++i)
            if (nums[i] == 1) q.push_back(i - static_cast<int>(q.size()));
        std::vector<long long> sum(q.size() + 1);
        for (int i = 0; i < std::ssize(q); ++i) sum[i + 1] = sum[i] + q[i];
        int left = k / 2, right = k - 1 - left;
        long long best = LLONG_MAX;
        for (int i = 0; i + k <= std::ssize(q); ++i) {
            int mid = i + left;
            long long cost =
                (sum[i + k] - sum[mid + 1]) - (sum[mid] - sum[i]) + static_cast<long long>(left - right) * q[mid];
            best = std::min(best, cost);
        }
        return static_cast<int>(best);
    }
};
""",
            trace=r"""
function run(a, k) {
  const p = a.flatMap((x, i) => (x ? [i] : [])), q = p.map((x, i) => x - i), S = [0]; q.forEach(x => S.push(S.at(-1) + x)); A.step(`Bring ${k} ones together.`, A.arr('nums', a, { hl: Object.fromEntries(p.map(i => [i, 'sel'])) })); A.step('Positions of the ones, and the same minus their rank.', A.arr('position', p), A.arr('position − rank', q)); A.step('Prefix sums of these values.', A.arr('position − rank', q), A.arr('prefix sum', S)); let b = Infinity; for (let i = 0; i + k <= q.length; i++) { const m = i + (k >> 1), c = q.slice(i, i + k).map(x => Math.abs(x - q[m])), s = c.reduce((x, y) => x + y); b = Math.min(b, s); A.step(`Ones ${i} to ${i + k - 1}: all go to the median ${q[m]}, cost ${s}.`, A.arr('position − rank', q, { range: [i, i + k - 1], hl: { [m]: 'ok' } }), A.arr('nums', a, { hl: Object.fromEntries(p.slice(i, i + k).map(j => [j, 'cur'])) }), A.vars({ cost: s, best: b })); } A.step(`${b} move${b === 1 ? '' : 's'}.`, A.text('Result', b, 'ok'));
}
A.scenario('Pairs', 'k = 2', () => run([1, 0, 0, 1, 0, 1], 2));
A.scenario('Three of five ones', 'k = 3', () => run([1, 0, 0, 1, 0, 1, 1, 0, 0, 1], 3));
""",
        ),
    ],
)
