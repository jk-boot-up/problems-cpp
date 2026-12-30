"""162. Find Peak Element"""

PROBLEM = dict(
    num=162,
    slug='find-peak-element',
    title='Find Peak Element',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
A **peak** is an element strictly greater than its neighbours. Given `nums` (with `nums[-1] = nums[n] = -∞` and no two adjacent values
equal), return the index of **any** peak, in O(log n).

**Example**
```
Input:  nums = [1,2,1,3,5,6,4]
Output: 1 or 5
```

**Constraints**
* `1 <= nums.length <= 1000`; `nums[i] != nums[i + 1]`
""",
    test=r"""
static FindPeakElement solution;

static bool isPeak(const std::vector<int>& a, int i) {
    return (i == 0 || a[i] > a[i - 1]) && (i == std::ssize(a) - 1 || a[i] > a[i + 1]);
}

TEST(examples) {
    std::vector<int> a = {1, 2, 3, 1};
    expectEqual(2, solution.findPeakElement(a));
    std::vector<int> b = {1, 2, 1, 3, 5, 6, 4};
    expectTrue(isPeak(b, solution.findPeakElement(b)));
}

TEST(edges) {
    expectEqual(0, solution.findPeakElement({1}));
    expectEqual(0, solution.findPeakElement({3, 2, 1}));
    expectEqual(2, solution.findPeakElement({1, 2, 3}));
}
""",
    versions=[
        dict(
            name='Linear scan',
            idea='Return the first index whose next value is smaller.',
            approach=r"""
**Scan.** The first `i` with `nums[i] > nums[i + 1]` is a peak (everything before it rises). If none, the last index is a peak.

* Time: **O(n)** — a single scan.
* Space: **O(1)** — one index.
""",
            code=r"""
class FindPeakElement {
public:
    int findPeakElement(const std::vector<int>& nums) {
        for (int i = 0; i + 1 < std::ssize(nums); ++i) {
            if (nums[i] > nums[i + 1]) return i;
        }
        return std::ssize(nums) - 1;
    }
};
""",
            trace=r"""
function run(a) {
  for (let i = 0; i + 1 < a.length; i++) {
    if (a[i] > a[i + 1]) { A.step(`${a[i]} > ${a[i + 1]}, and everything before it was rising, so index ${i} is a peak.`, A.arr('nums', a, { hl: { [i]: 'ok' } }), A.text('Result', i, 'ok')); return; }
    A.step(`${a[i]} < ${a[i + 1]}: still rising.`, A.arr('nums', a, { hl: { [i]: 'cur' } }));
  }
  A.step('Rising all the way, so the last index is a peak.', A.text('Result', a.length - 1, 'ok'));
}
A.scenario('Two peaks', 'nums = [1,2,1,3,5,6,4]', () => run([1, 2, 1, 3, 5, 6, 4]));
""",
        ),
        dict(
            name='Binary search uphill',
            idea='Walk uphill: if the next element is larger, a peak lies to the right; otherwise mid is on a downslope or a peak.',
            approach=r"""
**Follow the slope.** If `nums[mid] < nums[mid + 1]`, the values rise to the right and must eventually come down (the edge is −∞),
so a peak exists in `mid + 1 .. hi`. Otherwise a peak exists in `lo .. mid`. Stop when `lo == hi`.

* Time: **O(log n)** — the range halves each step.
* Space: **O(1)** — two indices.
""",
            code=r"""
class FindPeakElement {
public:
    int findPeakElement(const std::vector<int>& nums) {
        int lo = 0, hi = std::ssize(nums) - 1;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (nums[mid] < nums[mid + 1]) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
};
""",
            trace=r"""
const bsView = (label, a, lo, hi, mid, extra = {}) => A.arr(label, a, { range: [lo, hi], ptr: [[lo, 'lo'], [hi, 'hi'], ...(mid >= 0 ? [[mid, 'mid']] : [])], hl: { ...(mid >= 0 ? { [mid]: 'cur' } : {}), ...extra } });

function run(a) {
  let lo = 0, hi = a.length - 1;
  A.step('Both ends are treated as −∞, so walking uphill must reach a peak somewhere.', A.arr('nums', a));
  while (lo < hi) {
    const mid = (lo + hi) >> 1, up = a[mid] < a[mid + 1];
    A.step(`mid = ${mid}: ${a[mid]} ${up ? `< ${a[mid + 1]}, so the slope rises to the right and a peak lies there` : `> ${a[mid + 1]}, so mid is a peak or a peak lies to its left`}.`, bsView('nums', a, lo, hi, mid, { [mid + 1]: 'alt' }));
    if (up) lo = mid + 1; else hi = mid;
  }
  A.step(`lo meets hi at index ${lo}: ${a[lo]} is a peak.`, A.arr('nums', a, { hl: { [lo]: 'ok' } }), A.text('Result', lo, 'ok'));
}
A.scenario('Two peaks', 'nums = [1,2,1,3,5,6,4]', () => run([1, 2, 1, 3, 5, 6, 4]));
""",
        ),
    ],
)
