"""852. Peak Index in a Mountain Array"""

PROBLEM = dict(
    num=852,
    slug='peak-index-in-a-mountain-array',
    title='Peak Index in a Mountain Array',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
`arr` strictly increases then strictly decreases. Return the index of the peak in O(log n).

**Example**
```
[0,1,0] → 1,   [0,2,1,0] → 1,   [0,10,5,2] → 1
```

**Constraints**
* `3 <= arr.length <= 10^5`
""",
    test=r"""
static PeakIndexInMountain solution;

TEST(examples) {
    expectEqual(1, solution.peakIndexInMountainArray({0, 1, 0}));
    expectEqual(1, solution.peakIndexInMountainArray({0, 2, 1, 0}));
    expectEqual(4, solution.peakIndexInMountainArray({1, 3, 5, 7, 9, 4, 2}));
}
""",
    versions=[
        dict(
            name='Walk up the mountain',
            idea='Go right until the next number is smaller.',
            approach=r"""
**Linear search.** The first number with a smaller successor is the top.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class PeakIndexInMountain {
public:
    int peakIndexInMountainArray(const std::vector<int>& arr) {
        int i = 0;
        while (arr[i] < arr[i + 1]) ++i;
        return i;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a) {
  A.step('Walk up as long as it rises.', A.arr('arr', a)); let i = 0; while (a[i] < a[i + 1]) { A.step(`${a[i]} to ${a[i + 1]}: still rising.`, A.arr('arr', a, { hl: { [i]: 'sel', [i + 1]: 'cur' } })); i++; } A.step(`${a[i + 1]} is smaller than ${a[i]}: the top is at ${i}.`, A.arr('arr', a, { hl: { [i]: 'ok', [i + 1]: 'bad' } })); A.step(`Index ${i}.`, A.text('Result', i, 'ok'));
}
A.scenario('Long way up', '[1,3,5,7,9,4,2]', () => run([1, 3, 5, 7, 9, 4, 2]));
A.scenario('Short way up', '[0,2,1,0]', () => run([0, 2, 1, 0]));
""",
        ),
        dict(
            name='Binary search on the slope',
            idea='Binary search on the slope: if arr[mid] < arr[mid + 1] the peak is to the right, otherwise at mid or to the left.',
            approach=r"""
**Follow the slope.** Same as Find Peak Element: move right while rising, otherwise move `hi` to `mid`.

* Time: **O(log n)** — binary search.
* Space: **O(1)** — two indices.
""",
            code=r"""
class PeakIndexInMountain {
public:
    int peakIndexInMountainArray(const std::vector<int>& arr) {
        int lo = 0, hi = std::ssize(arr) - 1;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (arr[mid] < arr[mid + 1]) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
};
""",
            trace=r"""
function run(a) {
  let lo = 0, hi = a.length - 1;
  while (lo < hi) { const mid = (lo + hi) >> 1, up = a[mid] < a[mid + 1]; A.step(`mid = ${mid}: ${a[mid]} ${up ? '<' : '>'} ${a[mid + 1]}, so the peak is ${up ? 'to the right' : 'at mid or to the left'}.`, A.arr('arr', a, { range: [lo, hi], hl: { [mid]: 'cur', [mid + 1]: 'alt' } })); if (up) lo = mid + 1; else hi = mid; }
  A.step(`The peak is ${a[lo]} at index ${lo}.`, A.arr('arr', a, { hl: { [lo]: 'ok' } }), A.text('Result', lo, 'ok'));
}
A.scenario('Mountain', 'arr = [1,3,5,7,9,4,2]', () => run([1, 3, 5, 7, 9, 4, 2]));
""",
        ),
    ],
)
