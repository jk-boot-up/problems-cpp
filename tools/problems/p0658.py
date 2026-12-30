"""658. Find K Closest Elements"""

PROBLEM = dict(
    num=658,
    slug='find-k-closest-elements',
    title='Find K Closest Elements',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
Given a sorted array, return the `k` elements closest to `x`, in ascending order. `a` is closer than `b` if `|a - x| < |b - x|`, or equal
distance and `a < b`.

**Example**
```
arr = [1,2,3,4,5], k = 4, x = 3  → [1,2,3,4]
arr = [1,1,2,3,4,5], k = 4, x = -1 → [1,1,2,3]
```

**Constraints**
* `1 <= k <= arr.length <= 10^4`
""",
    test=r"""
static FindKClosestElements solution;

TEST(examples) {
    expectEqual({1, 2, 3, 4}, solution.findClosestElements({1, 2, 3, 4, 5}, 4, 3));
    expectEqual({1, 1, 2, 3}, solution.findClosestElements({1, 1, 2, 3, 4, 5}, 4, -1));
    expectEqual({3, 4}, solution.findClosestElements({1, 3, 4, 8}, 2, 5));
}
""",
    versions=[
        dict(
            name='Sort by distance',
            idea='Order all numbers by their distance to x and take the first k.',
            approach=r"""
**Complete sorting.** Compare by distance; if equal, the smaller number comes first. Because the sort is stable and the array is ascending, this happens by itself. The chosen numbers must be sorted again at the end.

* Time: **O(n log n)** — sorting all numbers.
* Space: **O(n)** — a list of all numbers.
""",
            code=r"""
class FindKClosestElements {
public:
    std::vector<int> findClosestElements(const std::vector<int>& arr, int k, int x) {
        std::vector<int> list(arr.begin(), arr.end());
        std::stable_sort(list.begin(), list.end(), [&](int a, int b) { return std::abs(a - x) < std::abs(b - x); });
        std::vector<int> closest(list.begin(), list.begin() + k);
        std::sort(closest.begin(), closest.end());
        return closest;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a, k, x) {
  A.step(`Distances to ${x}.`, A.arr('arr', a)); const D = []; a.forEach((v, i) => { D.push(`${v}: ${Math.abs(v - x)}`); A.step(`${v} has the distance ${Math.abs(v - x)}.`, A.arr('arr', a, { hl: { [i]: 'cur' } }), A.arr('value: distance', D)); }); const S = a.slice().sort((p, q) => Math.abs(p - x) - Math.abs(q - x) || p - q); A.step('Sort by distance.', A.arr('sorted', S)); A.step(`Take the first ${k}.`, A.arr('sorted', S, { hl: Object.fromEntries([...Array(k).keys()].map(i => [i, 'ok'])) })); A.step('Sort them by value.', A.arr('Result', S.slice(0, k).sort((p, q) => p - q)));
}
A.scenario('Between two numbers', 'k = 3, x = 6', () => run([1, 2, 3, 4, 5, 7, 9, 11], 3, 6));
A.scenario('Equal distances', 'k = 2, x = 3', () => run([1, 2, 4, 5], 2, 3));
""",
        ),
        dict(
            name='Shrink from both ends',
            idea='Remove the farther end until k numbers are left.',
            approach=r"""
**Two pointers.** The answer is a contiguous part. The farthest number is always one of the two ends. With equal distances, the larger number is removed.

* Time: **O(n)** — `n - k` removals and `k` copies.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class FindKClosestElements {
public:
    std::vector<int> findClosestElements(const std::vector<int>& arr, int k, int x) {
        int left = 0, right = std::ssize(arr) - 1;
        while (right - left >= k) {
            if (std::abs(arr[left] - x) > std::abs(arr[right] - x)) ++left;
            else --right;
        }
        std::vector<int> out;
        for (int i = left; i <= right; ++i) out.push_back(arr[i]);
        return out;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a, k, x) {
  let l = 0, r = a.length - 1; A.step(`Keep ${k} numbers close to ${x}.`, A.arr('arr', a)); while (r - l >= k) { const p = Math.abs(a[l] - x), q = Math.abs(a[r] - x), L = p > q; A.step(`Distances ${p} and ${q}: remove ${L ? a[l] : a[r]}${p === q ? ', the larger one' : ''}.`, A.arr('arr', a, { range: [l, r], hl: { [l]: L ? 'bad' : 'cur', [r]: L ? 'cur' : 'bad' } })); if (L) l++; else r--; } A.step(`${k} numbers are left.`, A.arr('arr', a, { range: [l, r], hl: Object.fromEntries([...Array(k).keys()].map(i => [l + i, 'ok'])) })); A.step('Done.', A.arr('Result', a.slice(l, r + 1)));
}
A.scenario('Between two numbers', 'k = 3, x = 6', () => run([1, 2, 3, 4, 5, 7, 9, 11], 3, 6));
A.scenario('Smaller than all', 'k = 4, x = -1', () => run([1, 1, 2, 3, 4, 5], 4, -1));
""",
        ),
        dict(
            name='Binary search on the window start',
            idea='Binary-search the left edge of the k-length window: compare the distances of x to arr[mid] and arr[mid + k].',
            approach=r"""
**Search the start.** The answer is a contiguous window `[lo, lo + k)`. For a candidate `mid`, if `x - arr[mid] > arr[mid + k] - x`, the
window should move right; otherwise left (ties keep the smaller values).

* Time: **O(log(n − k) + k)** — the search plus building the output.
* Space: **O(1)** — apart from the output.
""",
            code=r"""
class FindKClosestElements {
public:
    std::vector<int> findClosestElements(const std::vector<int>& arr, int k, int x) {
        int lo = 0, hi = std::ssize(arr) - k;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (x - arr[mid] > arr[mid + k] - x) lo = mid + 1;
            else hi = mid;
        }
        std::vector<int> out;
        for (int i = lo; i < lo + k; ++i) out.push_back(arr[i]);
        return out;
    }
};
""",
            trace=r"""
function run(a, k, x) {
  let lo = 0, hi = a.length - k;
  A.step(`The answer is a window of ${k} elements. Search for its left edge between 0 and ${hi}.`, A.arr('arr', a), A.vars({ x }));
  while (lo < hi) {
    const mid = (lo + hi) >> 1, right = x - a[mid] > a[mid + k] - x;
    A.step(`Window starting at ${mid}: compare ${a[mid]} (distance ${x - a[mid]}) with ${a[mid + k]} just outside (distance ${a[mid + k] - x}). ${right ? 'The outside value is closer: move right.' : 'Keep this start or move left.'}`, A.arr('arr', a, { range: [mid, mid + k - 1], hl: { [mid]: 'cur', [mid + k]: 'alt' } }));
    if (right) lo = mid + 1; else hi = mid;
  }
  A.step(`The closest window starts at ${lo}: [${a.slice(lo, lo + k)}].`, A.arr('arr', a, { range: [lo, lo + k - 1], hl: Object.fromEntries([...Array(k)].map((_, t) => [lo + t, 'ok'])) }), A.text('Result', JSON.stringify(a.slice(lo, lo + k)), 'ok'));
}
A.scenario('x = 6', 'arr = [1,2,3,4,5,7,9,11], k = 3', () => run([1, 2, 3, 4, 5, 7, 9, 11], 3, 6));
""",
        ),
    ],
)
