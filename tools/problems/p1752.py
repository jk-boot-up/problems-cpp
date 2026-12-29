"""1752. Check if Array Is Sorted and Rotated"""

PROBLEM = dict(
    num=1752,
    slug='check-if-array-is-sorted-and-rotated',
    title='Check if Array Is Sorted and Rotated',
    diff='Easy',
    topic='Array',
    spec=r"""
Return `true` if `nums` is a non-decreasing array rotated by any number of positions (also zero).

**Example**
```
[3,4,5,1,2] → true
[2,1,3,4]   → false
[1,2,3]     → true
```

**Constraints**
* `1 <= nums.length <= 100`
""",
    test=r"""
static SortedAndRotated solution;

TEST(examples) {
    expectTrue(solution.check({3, 4, 5, 1, 2}));
    expectFalse(solution.check({2, 1, 3, 4}));
    expectTrue(solution.check({1, 2, 3}));
    expectTrue(solution.check({1, 1, 1}));
    expectFalse(solution.check({1, 3, 2, 4}));
}
""",
    versions=[
        dict(
            name='Try every rotation',
            idea='Check for each starting position whether the array is sorted from there.',
            approach=r"""
**Brute force.** For every start, compare `n - 1` neighbours going around the circle.

* Time: **O(n²)** — `n` starts.
* Space: **O(1)**
""",
            code=r"""
class SortedAndRotated {
public:
    bool check(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        for (int start = 0; start < n; ++start) {
            int i = 1;
            while (i < n && nums[(start + i - 1) % n] <= nums[(start + i) % n]) ++i;
            if (i == n) return true;
        }
        return false;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  A.step('Read the array from every start.', A.arr('nums', a)); for (let s = 0; s < a.length; s++) { const b = [...a.slice(s), ...a.slice(0, s)], i = b.findIndex((x, k) => k && b[k - 1] > x); A.step(i < 0 ? `From ${s}: sorted.` : `From ${s}: ${b[i - 1]} is before ${b[i]}.`, A.arr('nums', a, { hl: { [s]: 'cur' } }), A.arr('read from there', b, { hl: i < 0 ? {} : { [i - 1]: 'bad', [i]: 'bad' } })); if (i < 0) { A.step('A sorted order was found.', A.text('Result', 'true', 'ok')); return; } }
  A.step('No start gives a sorted order.', A.text('Result', 'false', 'bad'));
}
A.scenario('Rotated', '[3,4,5,1,2]', () => run([3, 4, 5, 1, 2]));
A.scenario('Two drops', '[2,1,3,4]', () => run([2, 1, 3, 4]));
""",
        ),
        dict(
            name='Count the drops',
            idea='A rotated sorted array, read as a circle, goes down at most once.',
            approach=r"""
**One place to fall.** In a circle, a sorted array drops only between its largest and its smallest element. Count positions where an element is larger than the next one, including from the last to the first. More than one means it was not sorted.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class SortedAndRotated {
public:
    bool check(const std::vector<int>& nums) {
        int drops = 0;
        for (int i = 0; i < std::ssize(nums); ++i)
            if (nums[i] > nums[(i + 1) % std::ssize(nums)]) ++drops;
        return drops <= 1;
    }
};
""",
            trace=r"""
function run(a) {
  let d = 0; A.step('Compare each element with the next one, in a circle.', A.arr('nums', a)); a.forEach((x, i) => { const j = (i + 1) % a.length, y = a[j]; if (x > y) d++; A.step(`${x} ${x > y ? '>' : '≤'} ${y}${x > y ? ': a drop' : ''}.`, A.arr('nums', a, { hl: { [i]: x > y ? 'bad' : 'ok', [j]: 'sel' } }), A.vars({ drops: d })); });
  A.step(`${d} drop${d === 1 ? '' : 's'}: ${d <= 1 ? 'sorted and rotated' : 'not a rotated sorted array'}.`, A.text('Result', d <= 1, d <= 1 ? 'ok' : 'bad'));
}
A.scenario('Rotated', '[3,4,5,1,2]', () => run([3, 4, 5, 1, 2]));
A.scenario('Two drops', '[2,1,3,4]', () => run([2, 1, 3, 4]));
""",
        ),
    ],
)
