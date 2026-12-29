"""238. Product of Array Except Self"""

PROBLEM = dict(
    num=238,
    slug='product-of-array-except-self',
    title='Product of Array Except Self',
    diff='Medium',
    topic='Array / String',
    spec=r"""
Given an integer array `nums`, return an array `answer` where `answer[i]` equals the product of every element of `nums`
**except** `nums[i]`. Do it in O(n) time **without using division**. Every prefix/suffix product fits in a 32-bit integer.

**Example 1**
```
Input:  nums = [1,2,3,4]
Output: [24,12,8,6]
```

**Example 2**
```
Input:  nums = [-1,1,0,-3,3]
Output: [0,0,9,0,0]
```

**Constraints**
* `2 <= nums.length <= 10^5`
* `-30 <= nums[i] <= 30`

**Follow-up:** O(1) extra space (the output array does not count).
""",
    test=r"""
static ProductExceptSelf solution;

TEST(example1) { expectEqual({24, 12, 8, 6}, solution.productExceptSelf({1, 2, 3, 4})); }

TEST(withZero) { expectEqual({0, 0, 9, 0, 0}, solution.productExceptSelf({-1, 1, 0, -3, 3})); }

TEST(twoElements) { expectEqual({3, 2}, solution.productExceptSelf({2, 3})); }
""",
    versions=[
        dict(
            name='Prefix and suffix arrays',
            idea='Precompute products to the left and to the right of every index, then multiply them.',
            approach=r"""
**Two helper arrays.** `left[i]` = product of `nums[0..i-1]`, `right[i]` = product of `nums[i+1..n-1]`;
`answer[i] = left[i] * right[i]`.

* Time: **O(n)** — three linear passes.
* Space: **O(n)** — two extra arrays besides the output.
""",
            code=r"""
class ProductExceptSelf {
public:
    std::vector<int> productExceptSelf(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> left(n);
        std::vector<int> right(n);
        std::vector<int> answer(n);
        left[0] = 1;
        for (int i = 1; i < n; ++i) left[i] = left[i - 1] * nums[i - 1];
        right[n - 1] = 1;
        for (int i = n - 2; i >= 0; --i) right[i] = right[i + 1] * nums[i + 1];
        for (int i = 0; i < n; ++i) answer[i] = left[i] * right[i];
        return answer;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length, L = new Array(n).fill(''), R = new Array(n).fill(''), ans = new Array(n).fill('');
  L[0] = 1;
  for (let i = 1; i < n; i++) L[i] = L[i - 1] * a[i - 1];
  A.step('left[i] is the product of everything before i.', A.arr('nums', a), A.arr('left', L, { hl: L.map((_, i) => [i, 'sel']) }));
  R[n - 1] = 1;
  for (let i = n - 2; i >= 0; i--) R[i] = R[i + 1] * a[i + 1];
  A.step('right[i] is the product of everything after i.', A.arr('nums', a), A.arr('left', L), A.arr('right', R, { hl: R.map((_, i) => [i, 'alt']) }));
  for (let i = 0; i < n; i++) { ans[i] = L[i] * R[i]; A.step(`answer[${i}] = left ${L[i]} × right ${R[i]} = ${ans[i]}.`, A.arr('left', L, { hl: { [i]: 'sel' } }), A.arr('right', R, { hl: { [i]: 'alt' } }), A.arr('answer', ans, { hl: { [i]: 'ok' } })); }
  A.step('Correct, but the two helper arrays cost O(n) extra space. The next version avoids them.', A.text('Result', JSON.stringify(ans), 'ok'));
}
A.scenario('Plain values', 'nums = [1,2,3,4]', () => run([1, 2, 3, 4]));
""",
        ),
        dict(
            name='Output array + running suffix',
            idea='answer[i] = (product of everything left of i) × (product of everything right of i), built in two passes.',
            approach=r"""
**Prefix and suffix products.** First pass, left to right: `answer[i]` = product of all values before `i`.
Second pass, right to left: keep a running `suffix` product and multiply it into `answer[i]`.

* Time: **O(n)** — two linear passes.
* Space: **O(1)** — besides the output, only the running suffix product.
""",
            code=r"""
class ProductExceptSelf {
public:
    std::vector<int> productExceptSelf(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> answer(n);
        answer[0] = 1;
        for (int i = 1; i < n; ++i) {
            answer[i] = answer[i - 1] * nums[i - 1];
        }
        int suffix = 1;
        for (int i = n - 1; i >= 0; --i) {
            answer[i] *= suffix;
            suffix *= nums[i];
        }
        return answer;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length, ans = new Array(n).fill('');
  ans[0] = 1;
  A.step('Pass 1, left to right: answer[i] holds the product of everything to the left of i. Nothing is left of index 0, so it starts at 1.', A.arr('nums', a), A.arr('answer', ans, { hl: { 0: 'ok' } }));
  for (let i = 1; i < n; i++) {
    ans[i] = ans[i - 1] * a[i - 1];
    A.step(`answer[${i}] = answer[${i - 1}] × nums[${i - 1}] = ${ans[i - 1]} × ${a[i - 1]} = ${ans[i]}.`, A.arr('nums', a, { hl: a.map((_, t) => [t, t < i ? 'sel' : '']) }), A.arr('answer', ans, { hl: { [i]: 'cur' } }));
  }
  let suf = 1;
  A.step('Pass 2, right to left: multiply in the product of everything to the right, kept in suffix.', A.arr('nums', a), A.arr('answer', ans), A.vars({ suffix: suf }));
  for (let i = n - 1; i >= 0; i--) {
    const before = ans[i]; ans[i] *= suf;
    A.step(`answer[${i}] = ${before} × suffix ${suf} = ${ans[i]}. Then suffix becomes ${suf} × ${a[i]} = ${suf * a[i]}.`, A.arr('nums', a, { hl: a.map((_, t) => [t, t > i ? 'alt' : t === i ? 'cur' : '']) }), A.arr('answer', ans, { hl: { [i]: 'ok' } }), A.vars({ suffix: suf * a[i] }));
    suf *= a[i];
  }
  A.step('Each answer is the left product times the right product, and we never divided.', A.arr('answer', ans, { hl: ans.map((_, t) => [t, 'ok']) }), A.text('Result', JSON.stringify(ans), 'ok'));
}
A.scenario('Plain values', 'nums = [1,2,3,4]', () => run([1, 2, 3, 4]));
A.scenario('Edge: contains a zero', 'nums = [-1,1,0,-3,3]', () => run([-1, 1, 0, -3, 3]));
""",
        ),
    ],
)
