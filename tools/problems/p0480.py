"""480. Sliding Window Median"""

PROBLEM = dict(
    num=480,
    slug='sliding-window-median',
    title='Sliding Window Median',
    diff='Hard',
    topic='Heap',
    spec=r"""
A window of size `k` slides over `nums` one step at a time. Return the median of each window (for even `k`, the mean of the two middle values).

**Example**
```
[1,3,-1,-3,5,3,6,7], k = 3   → [1,-1,-1,3,5,6]
[1,2,3,4,2,3,1,4,2], k = 3   → [2,3,3,3,2,3,2]
```

**Constraints**
* `1 <= k <= nums.length <= 10^5`
""",
    test=r"""
static SlidingWindowMedian solution;

TEST(examples) {
    expectNear(std::vector<double>{1, -1, -1, 3, 5, 6}, solution.medianSlidingWindow({1, 3, -1, -3, 5, 3, 6, 7}, 3),
               1e-5);
    expectNear(std::vector<double>{2, 3, 3, 3, 2, 3, 2}, solution.medianSlidingWindow({1, 2, 3, 4, 2, 3, 1, 4, 2}, 3),
               1e-5);
    expectNear(std::vector<double>{2147483647.0}, solution.medianSlidingWindow({2147483647, 2147483647}, 2), 1e-5);
    expectNear(std::vector<double>{1.5, 2.5, 3.5}, solution.medianSlidingWindow({1, 2, 3, 4}, 2), 1e-5);
    expectNear(std::vector<double>{5, 1, 9}, solution.medianSlidingWindow({5, 1, 9}, 1), 1e-5);
}
""",
    versions=[
        dict(
            name='Sorted window',
            idea='Keep the window as a sorted array; insert and delete with binary search.',
            approach=r"""
**One sorted array.** The median can be read from the middle. Moving the window deletes one value and inserts another, shifting up to `k` elements.

* Time: **O(n · k)** — shifting elements in every step.
* Space: **O(k)** — the sorted window.
""",
            code=r"""
class SlidingWindowMedian {
public:
    std::vector<double> medianSlidingWindow(const std::vector<int>& nums, int k) {
        std::vector<int> window;  // always sorted
        std::vector<double> medians(nums.size() - k + 1);
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (i >= k) window.erase(std::lower_bound(window.begin(), window.end(), nums[i - k]));
            window.insert(std::lower_bound(window.begin(), window.end(), nums[i]), nums[i]);
            if (i >= k - 1) medians[i - k + 1] = (static_cast<double>(window[(k - 1) / 2]) + window[k / 2]) / 2;
        }
        return medians;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, k) {
  const out = [], w = []; A.step('Keep the window sorted.', A.arr('nums', a)); a.forEach((x, i) => { if (i >= k) w.splice(w.indexOf(a[i - k]), 1); let p = w.findIndex(v => v >= x); if (p < 0) p = w.length; w.splice(p, 0, x); const full = i >= k - 1; if (full) out.push((w[(k - 1) >> 1] + w[k >> 1]) / 2); A.step(`${i >= k ? `Delete ${a[i - k]}, insert` : 'Insert'} ${x} at place ${p}.${full ? ` Median ${out.at(-1)}.` : ''}`, A.arr('nums', a, { range: [Math.max(0, i - k + 1), i] }), A.arr('sorted window', w, { hl: { [p]: 'cur', ...(full ? { [(k - 1) >> 1]: 'ok', [k >> 1]: 'ok' } : {}) } }), A.arr('medians', out)); }); A.step('Every window has its median.', A.arr('Result', out));
}
A.scenario('Odd window', '[1,3,-1,-3,5,3,6,7], k = 3', () => run([1, 3, -1, -3, 5, 3, 6, 7], 3));
""",
        ),
        dict(
            name='Two balanced halves',
            idea='Keep the smaller half and the larger half of the window in two sorted sets; the median sits where they meet.',
            approach=r"""
**Removable heaps.** A normal heap cannot delete an arbitrary element quickly, but a `std::set` of indices ordered by value can. `low` holds the smaller half and may have one element more than `high`. After adding and removing, move one element to restore the sizes. Use `long long` for the mean, to avoid overflow.

* Time: **O(n log k)** — a constant number of set operations per step.
* Space: **O(k)** — both sets.
""",
            code=r"""
class SlidingWindowMedian {
public:
    std::vector<double> medianSlidingWindow(const std::vector<int>& nums, int k) {
        auto byValue = [&](int a, int b) { return nums[a] != nums[b] ? nums[a] < nums[b] : a < b; };
        std::set<int, decltype(byValue)> low(byValue), high(byValue);  // indices, so equal values stay distinct
        std::vector<double> medians(nums.size() - k + 1);
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (i >= k && low.erase(i - k) == 0) high.erase(i - k);
            low.insert(i);
            high.insert(*low.rbegin());
            low.erase(std::prev(low.end()));
            while (low.size() < high.size()) {
                low.insert(*high.begin());
                high.erase(high.begin());
            }
            if (i < k - 1) continue;
            double middle = nums[*low.rbegin()];
            medians[i - k + 1] = k % 2 == 1 ? middle : (middle + nums[*high.begin()]) / 2;
        }
        return medians;
    }
};
""",
            trace=r"""
function run(a, k) {
  const out = []; let w = []; A.step(`Keep the window of ${k} in two halves.`, A.arr('nums', a)); a.forEach((x, i) => { const gone = i >= k ? a[i - k] : null; if (gone !== null) w.splice(w.indexOf(gone), 1); w.push(x); w.sort((p, q) => p - q); const h = Math.ceil(w.length / 2), lo = w.slice(0, h), hi = w.slice(h); if (i < k - 1) { A.step(`Add ${x}. The window is not full yet.`, A.arr('nums', a, { range: [0, i], hl: { [i]: 'cur' } }), A.arr('lower half', lo, { noIdx: true }), A.arr('upper half', hi, { noIdx: true })); return; } const m = k % 2 ? lo.at(-1) : (lo.at(-1) + hi[0]) / 2; out.push(m); A.step(`${gone === null ? '' : `Remove ${gone}. `}Add ${x}. The median is ${k % 2 ? `the largest of the lower half: ${m}` : `the mean of ${lo.at(-1)} and ${hi[0]}: ${m}`}.`, A.arr('nums', a, { range: [i - k + 1, i], hl: { [i]: 'cur' } }), A.arr('lower half', lo, { noIdx: true, hl: { [lo.length - 1]: 'ok' } }), A.arr('upper half', hi, { noIdx: true, hl: k % 2 ? {} : { 0: 'ok' } }), A.arr('medians', out)); }); A.step('Every window has its median.', A.arr('Result', out));
}
A.scenario('Odd window', '[1,3,-1,-3,5,3,6,7], k = 3', () => run([1, 3, -1, -3, 5, 3, 6, 7], 3));
A.scenario('Even window', '[4,1,7,2,6], k = 4', () => run([4, 1, 7, 2, 6], 4));
""",
        ),
    ],
)
