"""1498. Number of Subsequences That Satisfy the Given Sum Condition"""

PROBLEM = dict(
    num=1498,
    slug='number-of-subsequences-that-satisfy-the-given-sum-condition',
    title='Number of Subsequences That Satisfy the Given Sum Condition',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
Count the non-empty subsequences of `nums` whose `min + max <= target`. Return the count modulo `10^9 + 7`.

**Example**
```
nums = [3,5,6,7],     target = 9  → 4    ([3], [3,5], [3,5,6], [3,6])
nums = [3,3,6,8],     target = 10 → 6
nums = [2,3,3,4,6,7], target = 12 → 61
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i], target <= 10^6`
""",
    test=r"""
static NumSubseqSumCondition solution;

TEST(examples) {
    expectEqual(4, solution.numSubseq({3, 5, 6, 7}, 9));
    expectEqual(6, solution.numSubseq({3, 3, 6, 8}, 10));
    expectEqual(61, solution.numSubseq({2, 3, 3, 4, 6, 7}, 12));
    expectEqual(0, solution.numSubseq({5}, 9));
}

TEST(largeIsReducedModulo) {
    std::vector<int> ones(100, 1);
    long long expected = 1;
    for (int i = 0; i < 100; ++i) expected = expected * 2 % 1'000'000'007;
    expectEqual((expected - 1 + 1'000'000'007) % 1'000'000'007, solution.numSubseq(ones, 2));
}
""",
    versions=[
        dict(
            name='Fixed smallest number',
            idea='For each smallest number, double the ways for every number that fits.',
            approach=r"""
**Sort and scan.** Only the smallest and the largest number count, so the order does not matter. With `nums[i]` as the smallest one, each later number that fits together with it may be taken or not, which doubles the number of ways.

* Time: **O(n²)** — a scan for each start.
* Space: **O(1)** — sorted in place; the sort needs O(log n) of stack.
""",
            code=r"""
class NumSubseqSumCondition {
public:
    int numSubseq(std::vector<int>& nums, int target) {
        std::sort(nums.begin(), nums.end());
        long long total = 0;
        for (int i = 0; i < std::ssize(nums) && 2 * nums[i] <= target; ++i) {
            long long ways = 1;
            for (int j = i + 1; j < std::ssize(nums) && nums[i] + nums[j] <= target; ++j)
                ways = 2 * ways % 1'000'000'007;
            total += ways;
        }
        return static_cast<int>(total % 1'000'000'007);
    }
};
""",
            tc='n2',
            sc='1',
            test=r"""
static NumSubseqSumCondition solution;

TEST(examples) {
    expectEqual(4, solution.numSubseq(lvalue(std::vector<int>{3, 5, 6, 7}), 9));
    expectEqual(6, solution.numSubseq(lvalue(std::vector<int>{3, 3, 6, 8}), 10));
    expectEqual(61, solution.numSubseq(lvalue(std::vector<int>{2, 3, 3, 4, 6, 7}), 12));
    expectEqual(0, solution.numSubseq(lvalue(std::vector<int>{5}), 9));
}

TEST(largeIsReducedModulo) {
    std::vector<int> ones(100, 1);
    long long expected = 1;
    for (int i = 0; i < 100; ++i) expected = expected * 2 % 1'000'000'007;
    expectEqual((expected - 1 + 1'000'000'007) % 1'000'000'007, solution.numSubseq(ones, 2));
}
""",
            trace=r"""
function run(a, t) {
  a = a.slice().sort((x, y) => x - y); let s = 0; A.step(`Sort. The smallest plus the largest number may be at most ${t}.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { if (2 * a[i] > t) { A.step(`${a[i]} + ${a[i]} is already larger than ${t}: stop.`, A.arr('nums', a, { hl: { [i]: 'bad' } }), A.vars({ total: s })); break; } let j = i + 1; while (j < a.length && a[i] + a[j] <= t) j++; const w = 2 ** (j - i - 1); s += w; A.step(`Smallest ${a[i]}: ${j - i - 1} other number${j - i === 2 ? '' : 's'} may be used, ${w} way${w > 1 ? 's' : ''}.`, A.arr('nums', a, { range: [i, j - 1], hl: { ...Object.fromEntries([...Array(j - i - 1).keys()].map(k => [i + 1 + k, 'ok'])), [i]: 'cur' } }), A.vars({ total: s })); } A.step(`${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Four numbers', '[3,5,6,7], target 9', () => run([3, 5, 6, 7], 9));
A.scenario('Six numbers', '[2,3,3,4,6,7], target 12', () => run([2, 3, 3, 4, 6, 7], 12));
""",
        ),
        dict(
            name='Sort, two pointers, powers of two',
            idea='After sorting, only the min and max matter; fixing the min, any subset of elements up to the farthest valid max works.',
            approach=r"""
**Fix the minimum.** A subsequence's min and max do not depend on order, so sort. With `lo` as the minimum, move `hi` left until
`nums[lo] + nums[hi] <= target`. Then every subset of `nums[lo+1..hi]` combined with `nums[lo]` is valid: `2^(hi - lo)` of them. If the
pair fails, `nums[hi]` is too big for every later minimum too, so drop it. Precompute powers of two mod `10^9 + 7`.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the powers.
""",
            code=r"""
class NumSubseqSumCondition {
    static constexpr int MOD = 1'000'000'007;

public:
    int numSubseq(const std::vector<int>& nums, int target) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        int n = std::ssize(a);
        std::vector<int> pow(n);
        pow[0] = 1;
        for (int i = 1; i < n; ++i) pow[i] = pow[i - 1] * 2 % MOD;
        int lo = 0, hi = n - 1;
        long long count = 0;
        while (lo <= hi) {
            if (a[lo] + a[hi] <= target) count = (count + pow[hi - lo++]) % MOD;
            else --hi;
        }
        return static_cast<int>(count);
    }
};
""",
            trace=r"""
function run(nums, target) {
  const a = nums.slice().sort((x, y) => x - y); let lo = 0, hi = a.length - 1, count = 0;
  A.step('Sort: only the smallest and largest element of a subsequence matter.', A.arr('sorted', a), A.vars({ target }));
  while (lo <= hi) {
    if (a[lo] + a[hi] <= target) { const w = 2 ** (hi - lo); count += w; A.step(`${a[lo]} + ${a[hi]} ≤ ${target}. With ${a[lo]} as the minimum, any subset of the ${hi - lo} element${hi - lo === 1 ? '' : 's'} after it up to index ${hi} works: 2^${hi - lo} = ${w}.`, A.arr('sorted', a, { range: [lo, hi], ptr: { [lo]: 'lo', [hi]: 'hi' } }), A.vars({ count })); lo++; }
    else { A.step(`${a[lo]} + ${a[hi]} > ${target}: ${a[hi]} is too big for this and every larger minimum. Drop it.`, A.arr('sorted', a, { range: [lo, hi], hl: { [hi]: 'bad' }, ptr: { [lo]: 'lo', [hi]: 'hi' } }), A.vars({ count })); hi--; }
  }
  A.step(`${count} valid subsequences.`, A.text('Result', count, 'ok'));
}
A.scenario('Example', '[3,5,6,7], target 9', () => run([3, 5, 6, 7], 9));
A.scenario('Bigger', '[2,3,3,4,6,7], target 12', () => run([2, 3, 3, 4, 6, 7], 12));
""",
        ),
    ],
)
