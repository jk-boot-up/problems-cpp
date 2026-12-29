"""1464. Maximum Product of Two Elements in an Array"""

PROBLEM = dict(
    num=1464,
    slug='maximum-product-of-two-elements-in-an-array',
    title='Maximum Product of Two Elements in an Array',
    diff='Easy',
    topic='Array',
    spec=r"""
Choose two different indices `i` and `j` and return the largest value of `(nums[i] - 1) * (nums[j] - 1)`.

**Example**
```
[3,4,5,2] → 12
[1,5,4,5] → 16
[3,7]     → 12
```

**Constraints**
* `2 <= nums.length <= 500`, `1 <= nums[i] <= 1000`
""",
    test=r"""
static MaxProductOfTwo solution;

TEST(examples) {
    expectEqual(12, solution.maxProduct({3, 4, 5, 2}));
    expectEqual(16, solution.maxProduct({1, 5, 4, 5}));
    expectEqual(12, solution.maxProduct({3, 7}));
    expectEqual(0, solution.maxProduct({1, 1}));
}
""",
    versions=[
        dict(
            name='All pairs',
            idea='Compute the product for each pair.',
            approach=r"""
**Brute force.** Two nested loops.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class MaxProductOfTwo {
public:
    int maxProduct(const std::vector<int>& nums) {
        int best = 0;
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = i + 1; j < std::ssize(nums); ++j) best = std::max(best, (nums[i] - 1) * (nums[j] - 1));
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let b = 0; A.step('Try every pair.', A.arr('nums', a)); a.forEach((x, i) => a.forEach((y, j) => { if (j <= i) return; const p = (x - 1) * (y - 1), w = p > b; if (w) b = p; A.step(`(${x} − 1) × (${y} − 1) = ${p}${w ? ', new best' : ''}.`, A.arr('nums', a, { hl: { [i]: w ? 'ok' : 'cur', [j]: w ? 'ok' : 'cur' } }), A.vars({ best: b })); })); A.step(`Best: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four numbers', '[3,4,5,2]', () => run([3, 4, 5, 2]));
""",
        ),
        dict(
            name='Sort',
            idea='Sort and use the last two elements.',
            approach=r"""
**Two largest at the end.** After sorting, they are in the last two places.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class MaxProductOfTwo {
public:
    int maxProduct(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        return (nums.back() - 1) * (nums[std::ssize(nums) - 2] - 1);
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(a) {
  A.step('Unsorted numbers.', A.arr('nums', a)); a = a.slice().sort((x, y) => x - y); const n = a.length; A.step('Sort them.', A.arr('nums', a)); A.step('The two largest are at the end.', A.arr('nums', a, { hl: { [n - 1]: 'ok', [n - 2]: 'ok' } })); const r = (a[n - 1] - 1) * (a[n - 2] - 1); A.step(`(${a[n - 1]} − 1) × (${a[n - 2]} − 1) = ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Four numbers', '[3,4,5,2]', () => run([3, 4, 5, 2]));
""",
        ),
        dict(
            name='Track the two largest',
            idea='All values are at least 1, so the two largest give the best product.',
            approach=r"""
**One pass, two variables.** `first >= second` are the two largest values so far. A new maximum pushes the old one to second place; a value in between replaces only the second.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class MaxProductOfTwo {
public:
    int maxProduct(const std::vector<int>& nums) {
        int first = 0, second = 0;
        for (int x : nums) {
            if (x > first) {
                second = first;
                first = x;
            } else if (x > second) second = x;
        }
        return (first - 1) * (second - 1);
    }
};
""",
            trace=r"""
function run(a) {
  let f = 0, s = 0; A.step('Keep the two largest values.', A.arr('nums', a)); a.forEach((x, i) => { let m; if (x > f) { s = f; f = x; m = 'the new largest'; } else if (x > s) { s = x; m = 'the new second largest'; } else m = 'too small'; A.step(`${x} is ${m}.`, A.arr('nums', a, { hl: { [i]: m[0] === 't' && m[1] === 'o' ? 'bad' : 'ok' } }), A.vars({ first: f, second: s || '–' })); }); A.step(`(${f} − 1) × (${s} − 1) = ${(f - 1) * (s - 1)}.`, A.text('Result', (f - 1) * (s - 1), 'ok'));
}
A.scenario('Rising, then falling', '[3,4,5,2]', () => run([3, 4, 5, 2]));
A.scenario('Equal largest values', '[1,5,4,5]', () => run([1, 5, 4, 5]));
""",
        ),
    ],
)
