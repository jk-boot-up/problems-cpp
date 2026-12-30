"""912. Sort an Array"""

PROBLEM = dict(
    num=912,
    slug='sort-an-array',
    title='Sort an Array',
    diff='Medium',
    topic='Sorting',
    spec=r"""
Sort `nums` in ascending order **without** built-in sort functions, in O(n log n) time and with as little extra space as possible.

**Example**
```
[5,2,3,1] → [1,2,3,5],   [5,1,1,2,0,0] → [0,0,1,1,2,5]
```

**Constraints**
* `1 <= nums.length <= 5 * 10^4`
""",
    test=r"""
static SortAnArray solution;

TEST(examples) {
    expectEqual({1, 2, 3, 5}, solution.sortArray(lvalue(std::vector<int>{5, 2, 3, 1})));
    expectEqual({0, 0, 1, 1, 2, 5}, solution.sortArray(lvalue(std::vector<int>{5, 1, 1, 2, 0, 0})));
}

TEST(random) {
    Random rnd(5);
    std::vector<int> values(5000);
    for (int& v : values) v = rnd.nextInt(-50'000, 50'000);
    std::vector<int> expected = values;
    std::sort(expected.begin(), expected.end());
    expectEqual(expected, solution.sortArray(values));
}
""",
    versions=[
        dict(
            name='Heap sort (in place)',
            idea='Build a max-heap in the array, then repeatedly swap the maximum to the end and repair the heap.',
            approach=r"""
**Heap sort.** Heapify bottom-up; then for `end = n-1 .. 1`, swap `a[0]` with `a[end]` and sift the new root down within `[0, end)`.

* Time: **O(n log n)** — n sift-downs of O(log n).
* Space: **O(1)** — in place.
""",
            code=r"""
class SortAnArray {
public:
    std::vector<int> sortArray(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        int n = std::ssize(a);
        for (int i = n / 2 - 1; i >= 0; --i) siftDown(a, i, n);
        for (int end = n - 1; end > 0; --end) {
            swap(a, 0, end);
            siftDown(a, 0, end);
        }
        return a;
    }

private:
    static void siftDown(std::vector<int>& a, int i, int n) {
        while (true) {
            int largest = i, l = 2 * i + 1, r = l + 1;
            if (l < n && a[l] > a[largest]) largest = l;
            if (r < n && a[r] > a[largest]) largest = r;
            if (largest == i) return;
            swap(a, i, largest);
            i = largest;
        }
    }

    static void swap(std::vector<int>& a, int i, int j) { std::swap(a[i], a[j]); }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(nums) {
  const a = nums.slice(), n = a.length;
  const sift = (i, m) => { while (true) { let b = i; const l = 2 * i + 1, r = l + 1; if (l < m && a[l] > a[b]) b = l; if (r < m && a[r] > a[b]) b = r; if (b === i) return; [a[i], a[b]] = [a[b], a[i]]; i = b; } };
  for (let i = (n >> 1) - 1; i >= 0; i--) sift(i, n);
  A.step('Turn the array into a max-heap: every parent is at least its children.', A.arr('heap', a, { hl: { 0: 'alt' } }));
  for (let end = n - 1; end > 0; end--) { [a[0], a[end]] = [a[end], a[0]]; sift(0, end); A.step(`Move the maximum to position ${end} and repair the heap.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((_, i) => [i, i >= end ? 'ok' : i === 0 ? 'alt' : ''])) })); }
}
A.scenario('Six numbers', 'nums = [5,1,1,2,0,0]', () => run([5, 1, 1, 2, 0, 0]));
""",
        ),
        dict(
            name='Merge sort',
            idea='Merge sort: split in half, sort both halves, merge them; always O(n log n).',
            approach=r"""
**Top-down merge sort** with one shared buffer: sort `[lo, mid]` and `[mid+1, hi]`, then merge them through the buffer.

* Time: **O(n log n)** — log n levels of linear merges.
* Space: **O(n)** — the buffer.
""",
            code=r"""
class SortAnArray {
public:
    std::vector<int> sortArray(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::vector<int> buf(a.size());
        sort(a, buf, 0, static_cast<int>(a.size()) - 1);
        return a;
    }

private:
    void sort(std::vector<int>& a, std::vector<int>& buf, int lo, int hi) {
        if (lo >= hi) return;
        int mid = std::midpoint(lo, hi);
        sort(a, buf, lo, mid);
        sort(a, buf, mid + 1, hi);
        int i = lo, j = mid + 1, k = lo;
        while (i <= mid && j <= hi) buf[k++] = a[i] <= a[j] ? a[i++] : a[j++];
        while (i <= mid) buf[k++] = a[i++];
        while (j <= hi) buf[k++] = a[j++];
        std::copy_n(buf.begin() + lo, hi - lo + 1, a.begin() + lo);
    }
};
""",
            trace=r"""
function run(nums) {
  const a = nums.slice();
  const sort = (lo, hi) => {
    if (lo >= hi) return;
    const mid = (lo + hi) >> 1; sort(lo, mid); sort(mid + 1, hi);
    const L = a.slice(lo, mid + 1), R = a.slice(mid + 1, hi + 1), m = []; let i = 0, j = 0;
    while (i < L.length && j < R.length) m.push(L[i] <= R[j] ? L[i++] : R[j++]); m.push(...L.slice(i), ...R.slice(j));
    m.forEach((v, t) => (a[lo + t] = v));
    A.step(`Merge [${L}] and [${R}] into [${m}].`, A.arr('nums', a, { range: [lo, hi], hl: Object.fromEntries(m.map((_, t) => [lo + t, 'ok'])) }));
  };
  A.step('Split the array in halves until single elements remain, then merge back up.', A.arr('nums', a));
  sort(0, a.length - 1);
}
A.scenario('Six numbers', 'nums = [5,1,1,2,0,0]', () => run([5, 1, 1, 2, 0, 0]));
""",
        ),
    ],
)
