"""724. Find Pivot Index"""

PROBLEM = dict(
    num=724,
    slug='find-pivot-index',
    title='Find Pivot Index',
    diff='Easy',
    topic='Prefix Sum',
    spec=r"""
Return the leftmost index where the sum of the elements to its left equals the sum of the elements to its right (an empty side sums to 0),
or `-1`.

**Example**
```
[1,7,3,6,5,6] → 3,   [1,2,3] → -1,   [2,1,-1] → 0
```

**Constraints**
* `1 <= nums.length <= 10^4`
""",
    test=r"""
static FindPivotIndex solution;

TEST(examples) {
    expectEqual(3, solution.pivotIndex({1, 7, 3, 6, 5, 6}));
    expectEqual(-1, solution.pivotIndex({1, 2, 3}));
    expectEqual(0, solution.pivotIndex({2, 1, -1}));
}
""",
    versions=[
        dict(
            name='Sum both sides each time',
            idea='For every index, add up everything on the left and on the right.',
            approach=r"""
**Brute force.** Neighbouring indices have almost the same sums, but they are computed again.

* Time: **O(n²)** — `n` additions per index.
* Space: **O(1)**
""",
            code=r"""
class FindPivotIndex {
public:
    int pivotIndex(const std::vector<int>& nums) {
        for (int i = 0; i < std::ssize(nums); ++i) {
            int left = 0, right = 0;
            for (int j = 0; j < i; ++j) left += nums[j];
            for (int j = i + 1; j < std::ssize(nums); ++j) right += nums[j];
            if (left == right) return i;
        }
        return -1;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  const S = v => v.reduce((x, y) => x + y, 0); A.step('Compare both sides of every index.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) { const l = S(a.slice(0, i)), r = S(a.slice(i + 1)), o = l === r; A.step(`Index ${i}: left ${l}, right ${r}${o ? ', equal' : ''}.`, A.arr('nums', a, { hl: { ...Object.fromEntries(a.map((_, j) => [j, j < i ? 'sel' : 'alt'])), [i]: o ? 'ok' : 'cur' } }), A.vars({ left: l, right: r })); if (o) { A.step(`Pivot ${i}.`, A.text('Result', i, 'ok')); return; } } A.step('No index fits.', A.text('Result', -1, 'bad'));
}
A.scenario('In the middle', '[1,7,3,6,5,6]', () => run([1, 7, 3, 6, 5, 6]));
A.scenario('No pivot', '[1,2,3]', () => run([1, 2, 3]));
""",
        ),
        dict(
            name='Total minus running left sum',
            idea='The pivot is where the sum to its left equals total − left − nums[i].',
            approach=r"""
**One total, one running sum.** The right side's sum is `total - left - nums[i]`; check it equals `left`, then add `nums[i]` to `left`.

* Time: **O(n)** — two passes.
* Space: **O(1)** — two sums.
""",
            code=r"""
class FindPivotIndex {
public:
    int pivotIndex(const std::vector<int>& nums) {
        int total = 0, left = 0;
        for (int x : nums) total += x;
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (left == total - left - nums[i]) return i;
            left += nums[i];
        }
        return -1;
    }
};
""",
            trace=r"""
function run(a) {
  const total = a.reduce((s, x) => s + x, 0); let left = 0;
  A.step(`The total is ${total}. At each index, right = total − left − nums[i].`, A.arr('nums', a), A.vars({ total }));
  for (let i = 0; i < a.length; i++) {
    const right = total - left - a[i];
    if (left === right) { A.step(`Index ${i}: left ${left} = right ${right}. Pivot found.`, A.arr('nums', a, { hl: { [i]: 'ok', ...Object.fromEntries(a.map((_, t) => [t, t < i ? 'sel' : t > i ? 'alt' : 'ok'])) } }), A.text('Result', i, 'ok')); return; }
    A.step(`Index ${i}: left ${left}, right ${right}. Not equal.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((_, t) => [t, t < i ? 'sel' : t > i ? 'alt' : 'cur'])) }), A.vars({ left, right }));
    left += a[i];
  }
  A.step('No pivot.', A.text('Result', -1, 'bad'));
}
A.scenario('Classic', 'nums = [1,7,3,6,5,6]', () => run([1, 7, 3, 6, 5, 6]));
""",
        ),
    ],
)
