"""268. Missing Number"""

PROBLEM = dict(
    num=268,
    slug='missing-number',
    title='Missing Number',
    diff='Easy',
    topic='Bit Manipulation',
    spec=r"""
`nums` contains `n` distinct numbers from the range `[0, n]`. Return the one number in the range that is missing.

**Example**
```
[3,0,1] → 2,   [0,1] → 2,   [9,6,4,2,3,5,7,0,1] → 8
```

**Constraints**
* `1 <= n <= 10^4`

**Follow-up:** O(1) extra space and O(n) time.
""",
    test=r"""
static MissingNumber solution;

TEST(examples) {
    expectEqual(2, solution.missingNumber({3, 0, 1}));
    expectEqual(2, solution.missingNumber({0, 1}));
    expectEqual(8, solution.missingNumber({9, 6, 4, 2, 3, 5, 7, 0, 1}));
}

TEST(zeroMissing) { expectEqual(0, solution.missingNumber({1})); }
""",
    versions=[
        dict(
            name='Gauss sum',
            idea='The expected sum 0 + 1 + … + n minus the actual sum is the missing number.',
            approach=r"""
**Arithmetic.** `n(n + 1)/2 - sum(nums)`.

* Time: **O(n)** — one pass to sum.
* Space: **O(1)** — one total.
""",
            code=r"""
class MissingNumber {
public:
    int missingNumber(const std::vector<int>& nums) {
        int n = std::ssize(nums), sum = n * (n + 1) / 2;
        for (int x : nums) sum -= x;
        return sum;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length, exp = n * (n + 1) / 2, act = a.reduce((s, v) => s + v, 0);
  A.step(`0 + 1 + … + ${n} = ${exp}.`, A.arr('nums', a), A.vars({ expected: exp }));
  A.step(`The values add up to ${act}. The difference ${exp} − ${act} = ${exp - act} is missing.`, A.vars({ expected: exp, actual: act }), A.text('Result', exp - act, 'ok'));
}
A.scenario('Missing 2', 'nums = [3,0,1]', () => run([3, 0, 1]));
""",
        ),
        dict(
            name='XOR indices and values',
            idea='XOR every index and every value; all present numbers cancel, leaving the missing one.',
            approach=r"""
**XOR.** Start with `x = n` and XOR in every index `i` and every value `nums[i]`. Each present number appears twice and cancels;
the missing one appears once.

* Time: **O(n)** — one pass.
* Space: **O(1)** — one accumulator.
""",
            code=r"""
class MissingNumber {
public:
    int missingNumber(const std::vector<int>& nums) {
        int x = std::ssize(nums);
        for (int i = 0; i < std::ssize(nums); ++i) x ^= i ^ nums[i];
        return x;
    }
};
""",
            trace=r"""
function run(a) {
  let x = a.length;
  A.step(`XOR together every number 0..${a.length} and every value in the array. Numbers that appear in both cancel out.`, A.arr('nums', a), A.vars({ acc: x }));
  a.forEach((v, i) => { x ^= i ^ v; A.step(`XOR in index ${i} and value ${v}: acc = ${x}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.vars({ acc: x })); });
  A.step(`Everything cancelled except ${x}: that number is missing.`, A.text('Result', x, 'ok'));
}
A.scenario('Missing 2', 'nums = [3,0,1]', () => run([3, 0, 1]));
""",
        ),
    ],
)
