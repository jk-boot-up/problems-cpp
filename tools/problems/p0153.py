"""153. Find Minimum in Rotated Sorted Array"""

PROBLEM = dict(
    num=153,
    slug='find-minimum-in-rotated-sorted-array',
    title='Find Minimum in Rotated Sorted Array',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
A sorted array of **unique** values was rotated between 1 and n times. Return its minimum element in O(log n).

**Example**
```
[3,4,5,1,2] → 1,  [4,5,6,7,0,1,2] → 0,  [11,13,15,17] → 11
```

**Constraints**
* `1 <= n <= 5000`; values are unique.
""",
    test=r"""
static FindMinimumRotated solution;

TEST(rotated) {
    expectEqual(1, solution.findMin({3, 4, 5, 1, 2}));
    expectEqual(0, solution.findMin({4, 5, 6, 7, 0, 1, 2}));
}

TEST(notRotated) { expectEqual(11, solution.findMin({11, 13, 15, 17})); }

TEST(single) { expectEqual(5, solution.findMin({5})); }
""",
    versions=[
        dict(
            name='Look for the break',
            idea='Go right until a number is smaller than the one before.',
            approach=r"""
**Linear search.** In a rotated sorted array, there is at most one falling place, and the minimum stands directly behind it. Without such a place, the first number is the minimum.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class FindMinimumRotated {
public:
    int findMin(const std::vector<int>& nums) {
        for (int i = 1; i < std::ssize(nums); ++i)
            if (nums[i] < nums[i - 1]) return nums[i];
        return nums[0];
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a) {
  A.step('Search a falling place.', A.arr('nums', a)); for (let i = 1; i < a.length; i++) { const o = a[i] < a[i - 1]; A.step(o ? `${a[i]} is smaller than ${a[i - 1]}: the break.` : `${a[i - 1]} to ${a[i]} rises.`, A.arr('nums', a, { hl: { [i - 1]: 'sel', [i]: o ? 'ok' : 'cur' } })); if (o) { A.step(`Minimum ${a[i]}.`, A.text('Result', a[i], 'ok')); return; } } A.step(`No break: the first number ${a[0]} is the minimum.`, A.arr('nums', a, { hl: { 0: 'ok' } }), A.text('Result', a[0], 'ok'));
}
A.scenario('Rotated', '[4,5,6,7,0,1,2]', () => run([4, 5, 6, 7, 0, 1, 2]));
A.scenario('Not rotated', '[11,13,15,17]', () => run([11, 13, 15, 17]));
""",
        ),
        dict(
            name='Binary search against the right end',
            idea='Compare mid with the right end: if mid is bigger, the drop (and the minimum) is to its right.',
            approach=r"""
**Look for the drop.** If `nums[mid] > nums[hi]`, the rotation point is right of `mid`: `lo = mid + 1`. Otherwise `mid..hi` is sorted,
so the minimum is at `mid` or to its left: `hi = mid`.

* Time: **O(log n)** — the range halves each step.
* Space: **O(1)** — two indices.
""",
            code=r"""
class FindMinimumRotated {
public:
    int findMin(const std::vector<int>& nums) {
        int lo = 0, hi = std::ssize(nums) - 1;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (nums[mid] > nums[hi]) lo = mid + 1;
            else hi = mid;
        }
        return nums[lo];
    }
};
""",
            trace=r"""
const bsView = (label, a, lo, hi, mid, extra = {}) => A.arr(label, a, { range: [lo, hi], ptr: [[lo, 'lo'], [hi, 'hi'], ...(mid >= 0 ? [[mid, 'mid']] : [])], hl: { ...(mid >= 0 ? { [mid]: 'cur' } : {}), ...extra } });

function run(a) {
  let lo = 0, hi = a.length - 1;
  A.step('The minimum sits right after the drop. Compare mid with the right end to find which side holds the drop.', A.arr('nums', a));
  while (lo < hi) {
    const mid = (lo + hi) >> 1, right = a[mid] > a[hi];
    A.step(`mid = ${mid} (${a[mid]}) ${right ? '>' : '≤'} right end ${a[hi]}: ${right ? 'the drop is to the right of mid' : 'mid..hi is sorted, so the minimum is at mid or to its left'}.`, bsView('nums', a, lo, hi, mid, { [hi]: 'alt' }));
    if (right) lo = mid + 1; else hi = mid;
  }
  A.step(`The minimum is ${a[lo]}, at index ${lo}.`, A.arr('nums', a, { hl: { [lo]: 'ok' } }), A.text('Result', a[lo], 'ok'));
}
A.scenario('Rotated', 'nums = [4,5,6,7,0,1,2]', () => run([4, 5, 6, 7, 0, 1, 2]));
A.scenario('Edge: not rotated', 'nums = [11,13,15,17]', () => run([11, 13, 15, 17]));
""",
        ),
    ],
)
