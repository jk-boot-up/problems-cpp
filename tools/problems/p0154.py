"""154. Find Minimum in Rotated Sorted Array II"""

PROBLEM = dict(
    num=154,
    slug='find-minimum-in-rotated-sorted-array-ii',
    title='Find Minimum in Rotated Sorted Array II',
    diff='Hard',
    topic='Binary Search',
    spec=r"""
A sorted array that may contain **duplicates** was rotated. Return its minimum value.

**Example**
```
[1,3,5] → 1,   [2,2,2,0,1] → 0,   [3,1,3] → 1
```

**Constraints**
* `1 <= n <= 5000`
""",
    test=r"""
static FindMinimumRotatedII solution;

TEST(examples) {
    expectEqual(1, solution.findMin({1, 3, 5}));
    expectEqual(0, solution.findMin({2, 2, 2, 0, 1}));
    expectEqual(1, solution.findMin({3, 1, 3}));
    expectEqual(1, solution.findMin({1, 1, 1, 1}));
}
""",
    versions=[
        dict(
            name='Search the drop',
            idea='Go through the array until a number is smaller than the one before.',
            approach=r"""
**One pass.** The sorted array was rotated, so there is at most one drop. The number behind it is the minimum. Without a drop, it is the first number. With many equal numbers, binary search cannot do better in the worst case either.

* Time: **O(n)** — up to all numbers.
* Space: **O(1)**
""",
            code=r"""
class FindMinimumRotatedII {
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
  A.step('Search a number that is smaller than the one before.', A.arr('nums', a)); for (let i = 1; i < a.length; i++) { const d = a[i] < a[i - 1]; A.step(`${a[i]} is ${d ? 'smaller' : 'not smaller'} than ${a[i - 1]}.`, A.arr('nums', a, { hl: { [i - 1]: 'sel', [i]: d ? 'ok' : 'cur' } })); if (d) { A.step(`${a[i]}.`, A.text('Result', a[i], 'ok')); return; } } A.step(`No drop: ${a[0]} is the minimum.`, A.text('Result', a[0], 'ok'));
}
A.scenario('Drop in the middle', '[2,2,2,0,1]', () => run([2, 2, 2, 0, 1]));
A.scenario('Not rotated', '[1,3,3,5]', () => run([1, 3, 3, 5]));
""",
        ),
        dict(
            name='Binary search with duplicate shrinking',
            idea='Compare mid with hi: bigger → minimum is right, smaller → left half, equal → just drop hi.',
            approach=r"""
**Three cases.** `nums[mid] > nums[hi]`: the minimum is right of mid. `<`: it is mid or left. `==`: we cannot tell, but `nums[hi]` has a copy
at `mid`, so dropping `hi` is safe.

* Time: **O(n)** — worst case with many duplicates; O(log n) for distinct values.
* Space: **O(1)** — indices.
""",
            code=r"""
class FindMinimumRotatedII {
public:
    int findMin(const std::vector<int>& nums) {
        int lo = 0, hi = std::ssize(nums) - 1;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (nums[mid] > nums[hi]) lo = mid + 1;
            else if (nums[mid] < nums[hi]) hi = mid;
            else --hi;
        }
        return nums[lo];
    }
};
""",
            trace=r"""
function run(a) {
  let lo = 0, hi = a.length - 1;
  while (lo < hi) { const mid = (lo + hi) >> 1; const c = a[mid] > a[hi] ? 'right' : a[mid] < a[hi] ? 'left' : 'eq'; A.step(c === 'right' ? `${a[mid]} > ${a[hi]}: the minimum is right of mid.` : c === 'left' ? `${a[mid]} < ${a[hi]}: the minimum is at mid or to its left.` : `${a[mid]} = ${a[hi]}: unclear, but hi has a copy at mid, so drop hi.`, A.arr('nums', a, { range: [lo, hi], hl: { [mid]: 'cur', [hi]: c === 'eq' ? 'bad' : 'alt' } })); if (c === 'right') lo = mid + 1; else if (c === 'left') hi = mid; else hi--; }
  A.step(`Minimum: ${a[lo]}.`, A.arr('nums', a, { hl: { [lo]: 'ok' } }), A.text('Result', a[lo], 'ok'));
}
A.scenario('Duplicates', 'nums = [2,2,2,0,1]', () => run([2, 2, 2, 0, 1]));
""",
        ),
    ],
)
