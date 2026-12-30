"""81. Search in Rotated Sorted Array II"""

PROBLEM = dict(
    num=81,
    slug='search-in-rotated-sorted-array-ii',
    title='Search in Rotated Sorted Array II',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
A sorted array, possibly with **duplicates**, was rotated. Return `true` if `target` is in it.

**Example**
```
nums = [2,5,6,0,0,1,2]: target 0 → true, target 3 → false
```

**Constraints**
* `1 <= nums.length <= 5000`

**Follow-up:** duplicates can make the worst case linear — why?
""",
    test=r"""
static SearchRotatedArrayII solution;

TEST(examples) {
    expectTrue(solution.search({2, 5, 6, 0, 0, 1, 2}, 0));
    expectFalse(solution.search({2, 5, 6, 0, 0, 1, 2}, 3));
    expectTrue(solution.search({1, 0, 1, 1, 1}, 0));
}
""",
    versions=[
        dict(
            name='Linear search',
            idea='Look at every number.',
            approach=r"""
**One pass.** With many equal numbers, even the binary search needs linear time in the worst case, so this simple search is not worse there.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class SearchRotatedArrayII {
public:
    bool search(const std::vector<int>& nums, int target) {
        for (int x : nums)
            if (x == target) return true;
        return false;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a, t) {
  A.step(`Search ${t}.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { const o = a[i] === t; A.step(o ? `${t} found at ${i}.` : `${a[i]} is not ${t}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad' } })); if (o) { A.step('Present.', A.text('Result', true, 'ok')); return; } } A.step('Absent.', A.text('Result', false, 'bad'));
}
A.scenario('Present', '[1,0,1,1,1], target 0', () => run([1, 0, 1, 1, 1], 0));
A.scenario('Absent', '[2,5,6,0,0,1,2], target 3', () => run([2, 5, 6, 0, 0, 1, 2], 3));
""",
        ),
        dict(
            name='Binary search with duplicate skipping',
            idea='Like the distinct version, but when lo, mid and hi are equal the sorted half is unknown, so shrink both ends.',
            approach=r"""
**Pick the sorted half when possible.** If `nums[lo] == nums[mid] == nums[hi]`, either half could hold the rotation, so just move `lo++`,
`hi--`. Otherwise one half is sorted; check whether the target lies inside it, exactly as in the distinct version.

* Time: **O(n)** — worst case with many duplicates; O(log n) when values are distinct.
* Space: **O(1)** — indices.
""",
            code=r"""
class SearchRotatedArrayII {
public:
    bool search(const std::vector<int>& nums, int target) {
        int lo = 0, hi = std::ssize(nums) - 1;
        while (lo <= hi) {
            int mid = std::midpoint(lo, hi);
            if (nums[mid] == target) return true;
            if (nums[lo] == nums[mid] && nums[mid] == nums[hi]) {
                ++lo;
                --hi;
            } else if (nums[lo] <= nums[mid]) {
                if (nums[lo] <= target && target < nums[mid]) hi = mid - 1;
                else lo = mid + 1;
            } else {
                if (nums[mid] < target && target <= nums[hi]) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        return false;
    }
};
""",
            trace=r"""
function run(a, t) {
  let lo = 0, hi = a.length - 1;
  while (lo <= hi) {
    const mid = (lo + hi) >> 1;
    if (a[mid] === t) { A.step(`nums[${mid}] = ${t}. Found.`, A.arr('nums', a, { hl: { [mid]: 'ok' } }), A.text('Result', 'true', 'ok')); return; }
    if (a[lo] === a[mid] && a[mid] === a[hi]) { A.step(`lo, mid and hi all hold ${a[mid]}: we cannot tell which half is sorted, so shrink both ends by one.`, A.arr('nums', a, { range: [lo, hi], hl: { [lo]: 'bad', [mid]: 'cur', [hi]: 'bad' } })); lo++; hi--; continue; }
    const leftSorted = a[lo] <= a[mid], inside = leftSorted ? a[lo] <= t && t < a[mid] : a[mid] < t && t <= a[hi];
    A.step(`The ${leftSorted ? 'left' : 'right'} half is sorted; ${t} is ${inside ? '' : 'not '}inside it, so go ${inside === leftSorted ? 'left' : 'right'}.`, A.arr('nums', a, { range: [lo, hi], hl: { [mid]: 'cur' } }));
    if (inside === leftSorted) hi = mid - 1; else lo = mid + 1;
  }
  A.step('Not found.', A.text('Result', 'false', 'bad'));
}
A.scenario('Ambiguous duplicates', 'nums = [1,0,1,1,1], target = 0', () => run([1, 0, 1, 1, 1], 0));
""",
        ),
    ],
)
