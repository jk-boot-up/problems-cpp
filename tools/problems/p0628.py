"""628. Maximum Product of Three Numbers"""

PROBLEM = dict(
    num=628,
    slug='maximum-product-of-three-numbers',
    title='Maximum Product of Three Numbers',
    diff='Easy',
    topic='Math',
    spec=r"""
Return the maximum product of three numbers in `nums`.

**Example**
```
[1,2,3] → 6,   [1,2,3,4] → 24,   [-1,-2,-3] → -6,   [-10,-10,1,3,2] → 300
```

**Constraints**
* `3 <= nums.length <= 10^4`; `-1000 <= nums[i] <= 1000`
""",
    test=r"""
static MaximumProductOfThree solution;

TEST(examples) {
    expectEqual(6, solution.maximumProduct({1, 2, 3}));
    expectEqual(24, solution.maximumProduct({1, 2, 3, 4}));
    expectEqual(-6, solution.maximumProduct({-1, -2, -3}));
    expectEqual(300, solution.maximumProduct({-10, -10, 1, 3, 2}));
}
""",
    versions=[
        dict(
            name='Test all triples',
            idea='Multiply each group of three numbers.',
            approach=r"""
**Brute force.** No special thought about negative numbers is needed.

* Time: **O(n³)** — all groups of three.
* Space: **O(1)**
""",
            code=r"""
class MaximumProductOfThree {
public:
    int maximumProduct(const std::vector<int>& nums) {
        int n = std::ssize(nums), best = INT_MIN;
        for (int i = 0; i < n; ++i)
            for (int j = i + 1; j < n; ++j)
                for (int k = j + 1; k < n; ++k) best = std::max(best, nums[i] * nums[j] * nums[k]);
        return best;
    }
};
""",
            tc='n3',
            sc='1',
            trace=r"""
function run(a) {
  let b = -Infinity; const n = a.length; A.step('Multiply all groups of three.', A.arr('nums', a)); for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) { const p = a[i] * a[j] * a[k], o = p > b; b = Math.max(b, p); const c = o ? 'ok' : 'sel'; A.step(`${a[i]} · ${a[j]} · ${a[k]} = ${p}${o ? ', a new maximum' : ''}.`, A.arr('nums', a, { hl: { [i]: c, [j]: c, [k]: c } }), A.vars({ best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two negative numbers help', '[-10,-10,1,3,2]', () => run([-10, -10, 1, 3, 2]));
A.scenario('Four numbers', '[1,2,3,4]', () => run([1, 2, 3, 4]));
""",
        ),
        dict(
            name='Sort and compare two candidates',
            idea='The answer uses the three largest numbers, or the two smallest and the largest.',
            approach=r"""
**Ends of the sorted array.** Two negative numbers give a positive product, so the two smallest can be useful together with the largest one. Everything else is worse than one of the two candidates.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — sorted in place; the sort needs O(log n) of stack.
""",
            code=r"""
class MaximumProductOfThree {
public:
    int maximumProduct(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int n = std::ssize(nums);
        return std::max(nums[n - 1] * nums[n - 2] * nums[n - 3], nums[0] * nums[1] * nums[n - 1]);
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(a) {
  A.step('Sort the numbers.', A.arr('nums', a)); a = a.slice().sort((x, y) => x - y); const n = a.length; A.step('Only the ends matter.', A.arr('nums', a)); const p = a[n - 1] * a[n - 2] * a[n - 3], q = a[0] * a[1] * a[n - 1]; A.step(`The three largest: ${a[n - 3]} · ${a[n - 2]} · ${a[n - 1]} = ${p}.`, A.arr('nums', a, { hl: { [n - 1]: 'ok', [n - 2]: 'ok', [n - 3]: 'ok' } })); A.step(`The two smallest and the largest: ${a[0]} · ${a[1]} · ${a[n - 1]} = ${q}.`, A.arr('nums', a, { hl: { 0: 'alt', 1: 'alt', [n - 1]: 'ok' } })); A.step(`The larger one is ${Math.max(p, q)}.`, A.text('Result', Math.max(p, q), 'ok'));
}
A.scenario('Two negative numbers help', '[-10,-10,1,3,2]', () => run([-10, -10, 1, 3, 2]));
A.scenario('Only negative numbers', '[-1,-2,-3,-4]', () => run([-1, -2, -3, -4]));
""",
        ),
        dict(
            name='Track top three and bottom two',
            idea='The best product is either the three largest values or the two smallest (most negative) times the largest.',
            approach=r"""
**One pass.** Keep the three largest and two smallest values. Answer `max(max1·max2·max3, min1·min2·max1)`.

* Time: **O(n)** — one pass.
* Space: **O(1)** — five numbers.
""",
            code=r"""
class MaximumProductOfThree {
public:
    int maximumProduct(const std::vector<int>& nums) {
        int max1 = INT_MIN, max2 = INT_MIN, max3 = INT_MIN;
        int min1 = INT_MAX, min2 = INT_MAX;
        for (int x : nums) {
            if (x > max1) {
                max3 = max2;
                max2 = max1;
                max1 = x;
            } else if (x > max2) {
                max3 = max2;
                max2 = x;
            } else if (x > max3) max3 = x;
            if (x < min1) {
                min2 = min1;
                min1 = x;
            } else if (x < min2) min2 = x;
        }
        return std::max(max1 * max2 * max3, min1 * min2 * max1);
    }
};
""",
            trace=r"""
function run(a) {
  const s = a.slice().sort((x, y) => x - y), n = s.length;
  A.step('Only five values matter: the three largest and the two smallest.', A.arr('sorted', s, { hl: { 0: 'alt', 1: 'alt', [n - 1]: 'sel', [n - 2]: 'sel', [n - 3]: 'sel' } }));
  const p1 = s[n - 1] * s[n - 2] * s[n - 3], p2 = s[0] * s[1] * s[n - 1];
  A.step(`Three largest: ${s[n - 3]} × ${s[n - 2]} × ${s[n - 1]} = ${p1}. Two smallest × largest: ${s[0]} × ${s[1]} × ${s[n - 1]} = ${p2}.`, A.vars({ threeLargest: p1, twoSmallestTimesLargest: p2 }));
  A.step(`Maximum product: ${Math.max(p1, p2)}.`, A.text('Result', Math.max(p1, p2), 'ok'));
}
A.scenario('Negatives help', 'nums = [-10,-10,1,3,2]', () => run([-10, -10, 1, 3, 2]));
""",
        ),
    ],
)
