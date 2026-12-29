"""414. Third Maximum Number"""

PROBLEM = dict(
    num=414,
    slug='third-maximum-number',
    title='Third Maximum Number',
    diff='Easy',
    topic='Array',
    spec=r"""
Return the third largest *different* value of `nums`, or the largest one if there are fewer than three.

**Example**
```
[3,2,1]   → 1
[1,2]     → 2
[2,2,3,1] → 1
```

**Constraints**
* `1 <= nums.length <= 10^4`, any `int` values
""",
    test=r"""
static ThirdMaximum solution;

TEST(examples) {
    expectEqual(1, solution.thirdMax({3, 2, 1}));
    expectEqual(2, solution.thirdMax({1, 2}));
    expectEqual(1, solution.thirdMax({2, 2, 3, 1}));
    expectEqual(INT_MIN, solution.thirdMax({1, 2, INT_MIN}));
}
""",
    versions=[
        dict(
            name='Sort',
            idea='Sort and count different values from the end.',
            approach=r"""
**Walk back.** After sorting, step from the largest down and count each change. At the third different value, stop.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class ThirdMaximum {
public:
    int thirdMax(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int n = std::ssize(nums), different = 1;
        for (int i = n - 2; i >= 0; --i)
            if (nums[i] != nums[i + 1] && ++different == 3) return nums[i];
        return nums[n - 1];
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(a) {
  a = a.slice().sort((x, y) => x - y); let d = 1; const n = a.length; A.step('Sort the array.', A.arr('nums', a)); A.step(`${a[n - 1]} is the largest.`, A.arr('nums', a, { hl: { [n - 1]: 'ok' } }), A.vars({ different: 1 })); for (let i = n - 2; i >= 0; i--) { const w = a[i] !== a[i + 1]; if (w) d++; A.step(w ? `${a[i]} is a new value.` : `${a[i]} again.`, A.arr('nums', a, { hl: { [i]: w ? 'ok' : 'cur' } }), A.vars({ different: d })); if (d === 3) { A.step(`Third largest: ${a[i]}.`, A.text('Result', a[i], 'ok')); return; } } A.step(`Fewer than three values: ${a[n - 1]}.`, A.text('Result', a[n - 1], 'ok'));
}
A.scenario('With duplicates', '[2,2,3,1,5]', () => run([2, 2, 3, 1, 5]));
""",
        ),
        dict(
            name='Three variables',
            idea='Keep the three largest different values while passing through the array.',
            approach=r"""
**A small podium.** Skip values that are already on the podium. A larger value moves the lower places down. An empty `std::optional` marks a free place, which also works when `INT_MIN` occurs in the array.

* Time: **O(n)** — constant work per element.
* Space: **O(1)**
""",
            code=r"""
class ThirdMaximum {
public:
    int thirdMax(const std::vector<int>& nums) {
        std::optional<int> first, second, third;
        for (int x : nums) {
            if (first == x || second == x || third == x) continue;
            if (!first || x > *first) {
                third = second;
                second = first;
                first = x;
            } else if (!second || x > *second) {
                third = second;
                second = x;
            } else if (!third || x > *third) {
                third = x;
            }
        }
        return third ? *third : *first;
    }
};
""",
            trace=r"""
function run(a) {
  const p = []; A.step('Keep the three largest different values.', A.arr('nums', a)); a.forEach((x, i) => { let s; if (p.includes(x)) s = `${x} is already there: skip.`; else { p.push(x); p.sort((q, r) => r - q); const d = p.length > 3 ? p.pop() : null; s = d === x ? `${x} is too small.` : `${x} takes place ${p.indexOf(x) + 1}${d !== null ? `, and ${d} drops out` : ''}.`; } A.step(s, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('first, second, third', p, { noIdx: true, hl: { [p.indexOf(x)]: 'ok' } })); }); const r = p.length > 2 ? p[2] : p[0]; A.step(p.length > 2 ? `Third largest: ${r}.` : `Fewer than three values: return the largest, ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('With duplicates', '[2,2,3,1,5]', () => run([2, 2, 3, 1, 5]));
A.scenario('Only two values', '[1,2,2]', () => run([1, 2, 2]));
""",
        ),
    ],
)
