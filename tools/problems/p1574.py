"""1574. Shortest Subarray to be Removed to Make Array Sorted"""

PROBLEM = dict(
    num=1574,
    slug='shortest-subarray-to-be-removed-to-make-array-sorted',
    title='Shortest Subarray to be Removed to Make Array Sorted',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
Remove one subarray (possibly empty) so that the remaining elements never fall. Return its smallest length.

**Example**
```
[1,2,3,10,4,2,3,5] → 3   (remove [10,4,2])
[5,4,3,2,1]        → 4
[1,2,3]            → 0
```

**Constraints**
* `1 <= arr.length <= 10^5`
""",
    test=r"""
static ShortestSubarrayToRemove solution;

TEST(examples) {
    expectEqual(3, solution.findLengthOfShortestSubarray({1, 2, 3, 10, 4, 2, 3, 5}));
    expectEqual(4, solution.findLengthOfShortestSubarray({5, 4, 3, 2, 1}));
    expectEqual(0, solution.findLengthOfShortestSubarray({1, 2, 3}));
    expectEqual(1, solution.findLengthOfShortestSubarray({1, 3, 2, 4}));
    expectEqual(0, solution.findLengthOfShortestSubarray({7}));
}
""",
    versions=[
        dict(
            name='Binary search in the sorted end',
            idea='For each element of the sorted beginning, search its partner.',
            approach=r"""
**Independent searches.** The end is sorted, so the first value that is at least `arr[left]` can be found by binary search.

* Time: **O(n log n)** — one search per element of the beginning.
* Space: **O(1)**
""",
            code=r"""
class ShortestSubarrayToRemove {
public:
    int findLengthOfShortestSubarray(const std::vector<int>& arr) {
        int n = std::ssize(arr), start = n - 1;
        while (start > 0 && arr[start - 1] <= arr[start]) --start;
        int best = start;
        for (int left = 0; left < start && (left == 0 || arr[left - 1] <= arr[left]); ++left) {
            int lo = start, hi = n;
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if (arr[mid] >= arr[left]) hi = mid;
                else lo = mid + 1;
            }
            best = std::min(best, lo - left - 1);
        }
        return best;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(a) {
  const n = a.length; let s = n - 1; while (s > 0 && a[s - 1] <= a[s]) s--; let b = s; A.step(`The sorted end starts at ${s}.`, A.arr('arr', a, { range: [s, n - 1] }), A.vars({ best: b })); for (let l = 0; l < s && (!l || a[l - 1] <= a[l]); l++) { let lo = s, hi = n; const p = []; while (lo < hi) { const m = (lo + hi) >> 1; p.push(m); if (a[m] >= a[l]) hi = m; else lo = m + 1; } b = Math.min(b, lo - l - 1); A.step(`First value ≥ ${a[l]}: ${lo < n ? `index ${lo}` : 'none'}. Remove ${lo - l - 1}.`, A.arr('arr', a, { range: [s, n - 1], hl: { ...Object.fromEntries(p.map(i => [i, 'alt'])), [l]: 'cur', ...(lo < n ? { [lo]: 'ok' } : {}) } }), A.vars({ best: b })); } A.step(`Shortest removal: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Remove the middle', '8 elements', () => run([1, 2, 3, 10, 4, 2, 3, 5]));
""",
        ),
        dict(
            name='Join a prefix and a suffix',
            idea='What remains is a sorted beginning and a sorted end that fit together.',
            approach=r"""
**Two pointers.** Find the start `right` of the longest sorted suffix. Removing everything before it is a first answer. Then go through the sorted prefix: for each `left`, move `right` forward until `arr[right] >= arr[left]`; the part between them must go. Larger `left` values need larger partners, so `right` never moves back.

* Time: **O(n)** — both pointers move only forward.
* Space: **O(1)**
""",
            code=r"""
class ShortestSubarrayToRemove {
public:
    int findLengthOfShortestSubarray(const std::vector<int>& arr) {
        int n = std::ssize(arr), right = n - 1;
        while (right > 0 && arr[right - 1] <= arr[right]) --right;
        if (right == 0) return 0;
        int best = right;
        for (int left = 0; left < right && (left == 0 || arr[left - 1] <= arr[left]); ++left) {
            while (right < n && arr[right] < arr[left]) ++right;
            best = std::min(best, right - left - 1);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length; let r = n - 1; A.step('Look for a sorted end.', A.arr('arr', a)); while (r > 0 && a[r - 1] <= a[r]) r--; const S = q => Object.fromEntries([...Array(n - q).keys()].map(i => [q + i, 'sel'])); if (!r) { A.step('The whole array is sorted already.', A.arr('arr', a, { hl: S(0) })); A.step('Nothing has to be removed.', A.text('Result', 0, 'ok')); return; } let b = r; A.step(`The sorted end starts at ${r}. Removing everything before it costs ${r}.`, A.arr('arr', a, { hl: S(r) }), A.vars({ best: b })); for (let l = 0; l < r; l++) { if (l && a[l - 1] > a[l]) { A.step(`${a[l]} is smaller than ${a[l - 1]}: the sorted beginning ends here.`, A.arr('arr', a, { hl: { [l]: 'bad' } })); break; } while (r < n && a[r] < a[l]) r++; b = Math.min(b, r - l - 1); A.step(r < n ? `Keep up to ${a[l]}, go on with ${a[r]}: remove ${r - l - 1}.` : `Nothing in the end is at least ${a[l]}: remove ${r - l - 1}.`, A.arr('arr', a, { hl: { ...Object.fromEntries(a.map((_, i) => [i, i <= l || i >= r ? 'ok' : 'bad'])) } }), A.vars({ best: b })); } A.step(`Shortest removal: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Remove the middle', '8 elements', () => run([1, 2, 3, 10, 4, 2, 3, 5]));
A.scenario('Falling array', '5 elements', () => run([5, 4, 3, 2, 1]));
""",
        ),
    ],
)
