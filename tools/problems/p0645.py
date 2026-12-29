"""645. Set Mismatch"""

PROBLEM = dict(
    num=645,
    slug='set-mismatch',
    title='Set Mismatch',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
A set held `1..n`, but one number was duplicated, replacing another. Given the resulting array `nums`, return `[duplicate, missing]`.

**Example**
```
[1,2,2,4] → [2,3],   [1,1] → [1,2]
```

**Constraints**
* `2 <= n <= 10^4`
""",
    test=r"""
static SetMismatch solution;

TEST(examples) {
    expectEqual({2, 3}, solution.findErrorNums({1, 2, 2, 4}));
    expectEqual({1, 2}, solution.findErrorNums({1, 1}));
    expectEqual({3, 1}, solution.findErrorNums({3, 2, 3}));
}
""",
    versions=[
        dict(
            name='Count each number by a search',
            idea='Go through the array for every number from 1 to n.',
            approach=r"""
**Brute force.** The number that occurs twice is the wrong one, the number that does not occur is missing.

* Time: **O(n²)** — one pass per number.
* Space: **O(1)**
""",
            code=r"""
class SetMismatch {
public:
    std::vector<int> findErrorNums(const std::vector<int>& nums) {
        std::vector<int> out(2);
        for (int x = 1; x <= std::ssize(nums); ++x) {
            int count = 0;
            for (int y : nums)
                if (y == x) ++count;
            if (count == 2) out[0] = x;
            if (count == 0) out[1] = x;
        }
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  const R = ['?', '?']; A.step(`Count each number from 1 to ${a.length}.`, A.arr('nums', a)); for (let x = 1; x <= a.length; x++) { const I = a.map((_, i) => i).filter(i => a[i] === x), c = I.length; if (c === 2) R[0] = x; if (!c) R[1] = x; A.step(`${x}: ${c === 2 ? 'twice, the duplicate' : c ? 'once' : 'never, the missing number'}.`, A.arr('nums', a, { hl: Object.fromEntries(I.map(i => [i, c === 2 ? 'bad' : 'ok'])) }), A.arr('duplicate, missing', R, { noIdx: true })); } A.step('Done.', A.arr('Result', R));
}
A.scenario('Larger number is missing', '[1,2,2,4]', () => run([1, 2, 2, 4]));
A.scenario('Smaller number is missing', '[3,2,3]', () => run([3, 2, 3]));
""",
        ),
        dict(
            name='Counting array',
            idea='Count occurrences of 1..n: the value seen twice is the duplicate, the value seen zero times is missing.',
            approach=r"""
**Counts.** `count[v]` for each value; the one with count 2 is the duplicate, the one with count 0 is missing.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the count array.
""",
            code=r"""
class SetMismatch {
public:
    std::vector<int> findErrorNums(const std::vector<int>& nums) {
        int n = std::ssize(nums), dup = -1, missing = -1;
        std::vector<int> count(n + 1);
        for (int x : nums) ++count[x];
        for (int v = 1; v <= n; ++v) {
            if (count[v] == 2) dup = v;
            if (count[v] == 0) missing = v;
        }
        return {dup, missing};
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length, cnt = new Array(n + 1).fill(0);
  a.forEach(x => cnt[x]++);
  A.step('Count how often each value 1..n appears.', A.arr('nums', a), A.arr('count (index = value)', cnt, { hl: { 0: 'dim' } }));
  const dup = cnt.indexOf(2), miss = cnt.findIndex((c, v) => v > 0 && c === 0);
  A.step(`${dup} appears twice; ${miss} never appears.`, A.arr('count (index = value)', cnt, { hl: { 0: 'dim', [dup]: 'bad', [miss]: 'alt' } }), A.text('Result', `[${dup}, ${miss}]`, 'ok'));
}
A.scenario('Classic', 'nums = [1,2,2,4]', () => run([1, 2, 2, 4]));
""",
        ),
        dict(
            name='Sums and squares',
            idea='Two equations lead to the two unknown numbers.',
            approach=r"""
**Arithmetic.** With the duplicate `d` and the missing number `m`, the sum differs by `d - m` from the expected one, and the sum of the squares by `d² - m²`. The quotient is `d + m`, so both numbers follow. The squares need `long long`.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class SetMismatch {
public:
    std::vector<int> findErrorNums(const std::vector<int>& nums) {
        long long difference = 0, squares = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            long long expected = i + 1, x = nums[i];
            difference += x - expected;
            squares += x * x - expected * expected;
        }
        long long sum = squares / difference;
        int duplicate = static_cast<int>((sum + difference) / 2);
        return {duplicate, static_cast<int>(sum - duplicate)};
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a) {
  let d = 0, q = 0; A.step('Compare the numbers with 1, 2, 3, …', A.arr('nums', a), A.arr('expected', a.map((_, i) => i + 1))); a.forEach((x, i) => { d += x - (i + 1); q += x * x - (i + 1) ** 2; A.step(`${x} instead of ${i + 1}: sums differ by ${d}, squares by ${q}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('expected', a.map((_, k) => k + 1), { hl: { [i]: 'cur' } }), A.vars({ 'd - m': d, 'd² - m²': q })); }); const s = q / d; A.step(`d + m = ${q} / ${d} = ${s}.`, A.vars({ 'd - m': d, 'd + m': s })); const u = (s + d) / 2; A.step(`Duplicate ${u}, missing ${s - u}.`, A.arr('Result', [u, s - u]));
}
A.scenario('Larger number is missing', '[1,2,2,4]', () => run([1, 2, 2, 4]));
A.scenario('Smaller number is missing', '[3,2,3]', () => run([3, 2, 3]));
""",
        ),
    ],
)
