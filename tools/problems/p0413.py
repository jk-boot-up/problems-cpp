"""413. Arithmetic Slices"""

PROBLEM = dict(
    num=413,
    slug='arithmetic-slices',
    title='Arithmetic Slices',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
An array is **arithmetic** if it has at least three elements and equal differences between neighbours. Return the number of arithmetic
contiguous subarrays of `nums`.

**Example**
```
[1,2,3,4] → 3   ([1,2,3], [2,3,4], [1,2,3,4])
[1]       → 0
```

**Constraints**
* `1 <= nums.length <= 5000`
""",
    test=r"""
static ArithmeticSlices solution;

TEST(examples) {
    expectEqual(3, solution.numberOfArithmeticSlices({1, 2, 3, 4}));
    expectEqual(0, solution.numberOfArithmeticSlices({1}));
    expectEqual(2, solution.numberOfArithmeticSlices({1, 2, 3, 8, 9, 10}));
    expectEqual(6, solution.numberOfArithmeticSlices({1, 3, 5, 7, 9}));
    expectEqual(1, solution.numberOfArithmeticSlices({7, 7, 7}));
}
""",
    versions=[
        dict(
            name='Extend from every start',
            idea='Lengthen each slice as long as the difference stays the same.',
            approach=r"""
**Brute force with early end.** Every extension beyond two numbers is one more slice. The first different step ends the search, since all longer slices contain it.

* Time: **O(n²)** — for one long run.
* Space: **O(1)**
""",
            code=r"""
class ArithmeticSlices {
public:
    int numberOfArithmeticSlices(const std::vector<int>& nums) {
        int count = 0;
        for (int i = 0; i + 2 < std::ssize(nums); ++i)
            for (int j = i + 2; j < std::ssize(nums) && nums[j] - nums[j - 1] == nums[i + 1] - nums[i]; ++j) ++count;
        return count;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let c = 0; A.step('Begin a slice at each place.', A.arr('nums', a)); for (let i = 0; i + 2 < a.length; i++) { const d = a[i + 1] - a[i]; for (let j = i + 2; j < a.length; j++) { const o = a[j] - a[j - 1] === d; if (o) c++; A.step(o ? `${a.slice(i, j + 1).join(', ')}: difference ${d}, a slice.` : `${a[j]} breaks the difference ${d}.`, A.arr('nums', a, { range: [i, j], hl: { [i]: 'sel', [j]: o ? 'ok' : 'bad' } }), A.vars({ count: c })); if (!o) break; } } A.step(`${c}.`, A.text('Result', c, 'ok'));
}
A.scenario('One run', '[1,3,5,7,9]', () => run([1, 3, 5, 7, 9]));
A.scenario('Two runs', '[1,2,3,8,9,10]', () => run([1, 2, 3, 8, 9, 10]));
""",
        ),
        dict(
            name='Run length DP',
            idea='If the slice ending at i − 1 extends to i, every one of those slices grows by one, plus one new 3-element slice.',
            approach=r"""
**Count slices ending here.** Let `cur` be the number of arithmetic slices ending at `i`. If `nums[i] - nums[i-1] == nums[i-1] - nums[i-2]`,
then `cur = previous cur + 1` (all earlier slices extend, plus the new three-element one); otherwise `cur = 0`. Sum `cur` over all `i`.

* Time: **O(n)** — one comparison per number.
* Space: **O(1)**.
""",
            code=r"""
class ArithmeticSlices {
public:
    int numberOfArithmeticSlices(const std::vector<int>& nums) {
        int total = 0, cur = 0;
        for (int i = 2; i < std::ssize(nums); ++i) {
            if (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]) total += ++cur;
            else cur = 0;
        }
        return total;
    }
};
""",
            trace=r"""
function run(nums) {
  let total = 0, cur = 0;
  A.step('cur = number of arithmetic slices that end at the current index.', A.arr('nums', nums), A.vars({ cur, total }));
  for (let i = 2; i < nums.length; i++) {
    const d1 = nums[i] - nums[i - 1], d0 = nums[i - 1] - nums[i - 2];
    if (d1 === d0) { cur++; total += cur; A.step(`Differences ${d0} and ${d1} match: the ${cur - 1} slice${cur - 1 === 1 ? '' : 's'} ending at ${i - 1} extend, plus [${nums.slice(i - 2, i + 1)}]. cur = ${cur}.`, A.arr('nums', nums, { range: [i - cur - 1, i], hl: { [i]: 'ok' } }), A.vars({ cur, total })); }
    else { cur = 0; A.step(`Differences ${d0} and ${d1} differ: the run breaks. cur = 0.`, A.arr('nums', nums, { hl: { [i]: 'bad' } }), A.vars({ cur, total })); }
  }
  A.step(`Total arithmetic slices: ${total}.`, A.text('Result', total, 'ok'));
}
A.scenario('One run', '[1,3,5,7,9]', () => run([1, 3, 5, 7, 9]));
A.scenario('Two runs', '[1,2,3,8,9,10]', () => run([1, 2, 3, 8, 9, 10]));
""",
        ),
    ],
)
