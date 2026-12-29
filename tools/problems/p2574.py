"""2574. Left and Right Sum Differences"""

PROBLEM = dict(
    num=2574,
    slug='left-and-right-sum-differences',
    title='Left and Right Sum Differences',
    diff='Easy',
    topic='Prefix Sum',
    spec=r"""
`leftSum[i]` is the sum of all numbers left of `i`, `rightSum[i]` the sum of all to its right. Return `|leftSum[i] - rightSum[i]|` for each index.

**Example**
```
[10,4,8,3] → [15,1,11,22]
[1]        → [0]
```

**Constraints**
* up to `1000` numbers
""",
    test=r"""
static LeftRightDifferences solution;

TEST(examples) {
    expectEqual({15, 1, 11, 22}, solution.leftRightDifference({10, 4, 8, 3}));
    expectEqual({0}, solution.leftRightDifference({1}));
}
""",
    versions=[
        dict(
            name='Two arrays',
            idea='Compute all left sums and all right sums separately.',
            approach=r"""
**Definition as code.** `left[i] = left[i-1] + nums[i-1]`, and the same from the right.

* Time: **O(n)** — three passes.
* Space: **O(n)** — two arrays.
""",
            code=r"""
class LeftRightDifferences {
public:
    std::vector<int> leftRightDifference(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> left(n);
        std::vector<int> right(n);
        std::vector<int> out(n);
        for (int i = 1; i < n; ++i) left[i] = left[i - 1] + nums[i - 1];
        for (int i = n - 2; i >= 0; --i) right[i] = right[i + 1] + nums[i + 1];
        for (int i = 0; i < n; ++i) out[i] = std::abs(left[i] - right[i]);
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const n = a.length, L = a.map(() => 0), R = a.map(() => 0); A.step('First the left sums.', A.arr('nums', a), A.arr('left', L)); for (let i = 1; i < n; i++) { L[i] = L[i - 1] + a[i - 1]; A.step(`Left of ${i}: ${L[i]}.`, A.arr('nums', a, { range: [0, i - 1] }), A.arr('left', L, { hl: { [i]: 'ok' } })); } for (let i = n - 2; i >= 0; i--) { R[i] = R[i + 1] + a[i + 1]; A.step(`Right of ${i}: ${R[i]}.`, A.arr('nums', a, { range: [i + 1, n - 1] }), A.arr('right', R, { hl: { [i]: 'ok' } })); } A.step('Subtract both.', A.arr('left', L), A.arr('right', R), A.arr('Result', L.map((x, i) => Math.abs(x - R[i]))));
}
A.scenario('Four numbers', '[10,4,8,3]', () => run([10, 4, 8, 3]));
""",
        ),
        dict(
            name='One running difference',
            idea='Going one step further moves a number from the right sum to the left sum.',
            approach=r"""
**Two sums.** At first, everything is on the right. At index `i`, remove the number from the right sum, write the difference, then add it to the left sum.

* Time: **O(n)** — two passes.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class LeftRightDifferences {
public:
    std::vector<int> leftRightDifference(const std::vector<int>& nums) {
        int left = 0, right = 0;
        for (int x : nums) right += x;
        std::vector<int> out(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i) {
            right -= nums[i];
            out[i] = std::abs(left - right);
            left += nums[i];
        }
        return out;
    }
};
""",
            trace=r"""
function run(a) {
  let l = 0, r = a.reduce((x, y) => x + y); const R = a.map(() => ''); A.step(`The total is ${r}.`, A.arr('nums', a), A.vars({ left: l, right: r })); a.forEach((x, i) => { r -= x; R[i] = Math.abs(l - r); A.step(`Index ${i}: |${l} − ${r}| = ${R[i]}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((_, j) => [j, j < i ? 'ok' : j > i ? 'alt' : 'cur'])) }), A.arr('out', R, { hl: { [i]: 'ok' } }), A.vars({ left: l, right: r })); l += x; }); A.step('All differences.', A.arr('Result', R));
}
A.scenario('Four numbers', '[10,4,8,3]', () => run([10, 4, 8, 3]));
A.scenario('Six numbers', '[2,7,1,5,3,6]', () => run([2, 7, 1, 5, 3, 6]));
""",
        ),
    ],
)
