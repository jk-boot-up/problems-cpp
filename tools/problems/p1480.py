"""1480. Running Sum of 1d Array"""

PROBLEM = dict(
    num=1480,
    slug='running-sum-of-1d-array',
    title='Running Sum of 1d Array',
    diff='Easy',
    topic='Prefix Sum',
    spec=r"""
Return the running sum: `runningSum[i] = nums[0] + … + nums[i]`.

**Example**
```
[1,2,3,4] → [1,3,6,10],   [1,1,1,1,1] → [1,2,3,4,5]
```

**Constraints**
* `1 <= nums.length <= 1000`
""",
    test=r"""
static RunningSum solution;

TEST(examples) {
    expectEqual({1, 3, 6, 10}, solution.runningSum({1, 2, 3, 4}));
    expectEqual({3, 4, 6, 16, 17}, solution.runningSum({3, 1, 2, 10, 1}));
}
""",
    versions=[
        dict(
            name='Add from the beginning each time',
            idea='Compute every sum on its own.',
            approach=r"""
**Brute force.** Each sum repeats all additions of the one before.

* Time: **O(n²)** — `i` additions for the sum at `i`.
* Space: **O(n)** — the result, because the original numbers are still needed.
""",
            code=r"""
class RunningSum {
public:
    std::vector<int> runningSum(const std::vector<int>& nums) {
        std::vector<int> sums(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = 0; j <= i; ++j) sums[i] += nums[j];
        return sums;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const S = a.map(() => ''); let k = 0; A.step('One sum per place.', A.arr('nums', a)); a.forEach((_, i) => { S[i] = a.slice(0, i + 1).reduce((x, y) => x + y, 0); k += i + 1; A.step(`${a.slice(0, i + 1).join(' + ')} = ${S[i]}.`, A.arr('nums', a, { range: [0, i], hl: { [i]: 'cur' } }), A.arr('sums', S, { hl: { [i]: 'ok' } }), A.vars({ 'numbers read': k })); }); A.step('Done.', A.arr('Result', S));
}
A.scenario('Five numbers', '[3,1,2,10,1]', () => run([3, 1, 2, 10, 1]));
A.scenario('Negative number', '[4,-6,3]', () => run([4, -6, 3]));
""",
        ),
        dict(
            name='Prefix sums',
            idea='Each prefix sum is the previous prefix sum plus the current value.',
            approach=r"""
**One pass.** `out[i] = out[i-1] + nums[i]`.

* Time: **O(n)** — one pass.
* Space: **O(1)** — apart from the output.
""",
            code=r"""
class RunningSum {
public:
    std::vector<int> runningSum(const std::vector<int>& nums) {
        std::vector<int> out = nums;
        for (int i = 1; i < std::ssize(out); ++i) out[i] += out[i - 1];
        return out;
    }
};
""",
            trace=r"""
function run(a) {
  const out = [a[0]];
  A.step(`The first running sum is just ${a[0]}.`, A.arr('nums', a), A.arr('running sum', out));
  for (let i = 1; i < a.length; i++) { out.push(out[i - 1] + a[i]); A.step(`${out[i - 1]} + ${a[i]} = ${out[i]}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('running sum', out, { hl: { [i]: 'ok', [i - 1]: 'sel' } })); }
}
A.scenario('Classic', 'nums = [3,1,2,10,1]', () => run([3, 1, 2, 10, 1]));
""",
        ),
    ],
)
