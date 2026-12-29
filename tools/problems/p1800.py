"""1800. Maximum Ascending Subarray Sum"""

PROBLEM = dict(
    num=1800,
    slug='maximum-ascending-subarray-sum',
    title='Maximum Ascending Subarray Sum',
    diff='Easy',
    topic='Array',
    spec=r"""
Return the largest sum of a strictly ascending subarray of positive numbers.

**Example**
```
[10,20,30,5,10,50]     → 65
[10,20,30,40,50]       → 150
[12,17,15,13,10,11,12] → 33
```

**Constraints**
* `1 <= nums.length <= 100`
""",
    test=r"""
static MaximumAscendingSum solution;

TEST(examples) {
    expectEqual(65, solution.maxAscendingSum({10, 20, 30, 5, 10, 50}));
    expectEqual(150, solution.maxAscendingSum({10, 20, 30, 40, 50}));
    expectEqual(33, solution.maxAscendingSum({12, 17, 15, 13, 10, 11, 12}));
    expectEqual(3, solution.maxAscendingSum({3, 3, 3}));
}
""",
    versions=[
        dict(
            name='Extend from each start',
            idea='Add from each start until the numbers stop rising.',
            approach=r"""
**Brute force.** The same runs are added up several times.

* Time: **O(n²)** — if the whole array is ascending.
* Space: **O(1)**
""",
            code=r"""
class MaximumAscendingSum {
public:
    int maxAscendingSum(const std::vector<int>& nums) {
        int best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int sum = nums[i];
            for (int j = i + 1; j < std::ssize(nums) && nums[j] > nums[j - 1]; ++j) sum += nums[j];
            best = std::max(best, sum);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let b = 0; A.step('Extend from every start.', A.arr('nums', a)); a.forEach((x, i) => { let j = i + 1, s = x; while (j < a.length && a[j] > a[j - 1]) s += a[j++]; b = Math.max(b, s); A.step(`From ${i}: ${a.slice(i, j).join(' + ')}${j - i > 1 ? ` = ${s}` : ''}.`, A.arr('nums', a, { range: [i, j - 1], hl: { [i]: 'cur' } }), A.vars({ best: b })); }); A.step(`Largest sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two runs', '6 numbers', () => run([10, 20, 30, 5, 10, 50]));
""",
        ),
        dict(
            name='Restart when the values stop rising',
            idea='Add while the numbers rise; otherwise begin a new sum.',
            approach=r"""
**One pass.** All numbers are positive, so the longest possible run up to each index has the largest sum.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MaximumAscendingSum {
public:
    int maxAscendingSum(const std::vector<int>& nums) {
        int sum = 0, best = 0, last = 0;
        for (int x : nums) {
            sum = x > last ? sum + x : x;
            best = std::max(best, sum);
            last = x;
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  let s = 0, b = 0, f = 0; A.step('Add up while the numbers rise.', A.arr('nums', a)); a.forEach((x, i) => { const u = !i || x > a[i - 1]; if (u) s += x; else { s = x; f = i; } b = Math.max(b, s); A.step(u ? `${x}: the sum rises to ${s}.` : `${x} is not larger than ${a[i - 1]}: start again.`, A.arr('nums', a, { range: [f, i], hl: { [i]: u ? 'ok' : 'bad' } }), A.vars({ sum: s, best: b })); }); A.step(`Largest sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two runs', '6 numbers', () => run([10, 20, 30, 5, 10, 50]));
A.scenario('Several restarts', '7 numbers', () => run([12, 17, 15, 13, 10, 11, 12]));
""",
        ),
    ],
)
