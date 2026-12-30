"""33. Search in Rotated Sorted Array"""

PROBLEM = dict(
    num=33,
    slug='search-in-rotated-sorted-array',
    title='Search in Rotated Sorted Array',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
A sorted array of **distinct** integers was rotated at an unknown pivot (e.g. `[0,1,2,4,5,6,7]` → `[4,5,6,7,0,1,2]`). Return the index
of `target`, or `-1`, in O(log n).

**Example**
```
nums = [4,5,6,7,0,1,2]:  target 0 → 4,  target 3 → -1
```

**Constraints**
* `1 <= nums.length <= 5000`; values are distinct.
""",
    test=r"""
static SearchRotatedArray solution;

static void searches(int target, int expected) {
    expectEqual(expected, solution.search({4, 5, 6, 7, 0, 1, 2}, target));
}

TEST(searchesTable) {
    searches(0, 4);
    searches(3, -1);
    searches(4, 0);
    searches(2, 6);
    searches(7, 3);
}

TEST(single) {
    expectEqual(-1, solution.search({1}, 0));
    expectEqual(0, solution.search({1}, 1));
}
""",
    versions=[
        dict(
            name='Find the rotation first',
            idea='One binary search finds the smallest number, a second one searches the target.',
            approach=r"""
**Two simple searches.** If the middle is larger than the last number, the smallest one lies to the right, otherwise at the middle or to the left. With this start index, the array can be read as if it were sorted: position `i` means index `(start + i) % n`. Then an ordinary binary search is enough.

* Time: **O(log n)** — two binary searches.
* Space: **O(1)**
""",
            code=r"""
class SearchRotatedArray {
public:
    int search(const std::vector<int>& nums, int target) {
        int n = std::ssize(nums), lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (nums[mid] > nums[hi]) lo = mid + 1;
            else hi = mid;
        }
        int start = lo;
        lo = 0;
        hi = n - 1;
        while (lo <= hi) {
            int mid = std::midpoint(lo, hi), index = (start + mid) % n;
            if (nums[index] == target) return index;
            if (nums[index] < target) lo = mid + 1;
            else hi = mid - 1;
        }
        return -1;
    }
};
""",
            tc='logn',
            sc='1',
            trace=r"""
function run(a, t) {
  const n = a.length; let l = 0, h = n - 1; A.step('First search the smallest number.', A.arr('nums', a)); while (l < h) { const m = (l + h) >> 1, r = a[m] > a[h]; A.step(`${a[m]} is ${r ? 'larger' : 'smaller'} than ${a[h]}: go ${r ? 'right' : 'left'}.`, A.arr('nums', a, { range: [l, h], hl: { [m]: 'cur' } })); if (r) l = m + 1; else h = m; } const s = l, S = a.map((_, i) => a[(s + i) % n]); A.step(`The sorted order begins at index ${s}.`, A.arr('nums', a, { hl: { [s]: 'ok' } }), A.arr('read from there', S)); l = 0; h = n - 1; while (l <= h) { const m = (l + h) >> 1, i = (s + m) % n, o = a[i] === t; A.step(`Position ${m} is index ${i}: ${a[i]}${o ? ', found' : a[i] < t ? ' is too small' : ' is too large'}.`, A.arr('read from there', S, { range: [l, h], hl: { [m]: o ? 'ok' : 'cur' } })); if (o) { A.step(`Index ${i}.`, A.text('Result', i, 'ok')); return; } if (a[i] < t) l = m + 1; else h = m - 1; } A.step(`${t} is not there.`, A.text('Result', -1, 'bad'));
}
A.scenario('Found after the rotation', 'target = 0', () => run([4, 5, 6, 7, 0, 1, 2], 0));
A.scenario('Absent', 'target = 3', () => run([4, 5, 6, 7, 0, 1, 2], 3));
""",
        ),
        dict(
            name='Binary search on the sorted half',
            idea='One half around mid is always sorted; check whether the target lies inside that sorted half.',
            approach=r"""
**Pick the sorted half.** If `nums[lo] <= nums[mid]`, the left half `lo..mid` is sorted: go left if the target lies in
`[nums[lo], nums[mid])`, otherwise go right. Otherwise the right half `mid..hi` is sorted: go right if the target lies in
`(nums[mid], nums[hi]]`, otherwise go left.

* Time: **O(log n)** — the range halves each step.
* Space: **O(1)** — a few indices.
""",
            code=r"""
class SearchRotatedArray {
public:
    int search(const std::vector<int>& nums, int target) {
        int lo = 0, hi = std::ssize(nums) - 1;
        while (lo <= hi) {
            int mid = std::midpoint(lo, hi);
            if (nums[mid] == target) return mid;
            if (nums[lo] <= nums[mid]) {
                if (nums[lo] <= target && target < nums[mid]) hi = mid - 1;
                else lo = mid + 1;
            } else {
                if (nums[mid] < target && target <= nums[hi]) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        return -1;
    }
};
""",
            trace=r"""
const bsView = (label, a, lo, hi, mid, extra = {}) => A.arr(label, a, { range: [lo, hi], ptr: [[lo, 'lo'], [hi, 'hi'], ...(mid >= 0 ? [[mid, 'mid']] : [])], hl: { ...(mid >= 0 ? { [mid]: 'cur' } : {}), ...extra } });

function run(a, t) {
  let lo = 0, hi = a.length - 1;
  A.step(`The array was sorted and then rotated. Look for ${t}.`, A.arr('nums', a), A.vars({ target: t }));
  while (lo <= hi) {
    const mid = (lo + hi) >> 1;
    if (a[mid] === t) { A.step(`nums[${mid}] = ${t}. Found it.`, A.arr('nums', a, { hl: { [mid]: 'ok' } }), A.text('Result', mid, 'ok')); return; }
    const leftSorted = a[lo] <= a[mid];
    const sorted = leftSorted ? [lo, mid] : [mid, hi];
    const inside = leftSorted ? a[lo] <= t && t < a[mid] : a[mid] < t && t <= a[hi];
    const sh = {}; for (let i = sorted[0]; i <= sorted[1]; i++) sh[i] = 'sel'; sh[mid] = 'cur';
    A.step(`mid = ${mid} (${a[mid]}). The ${leftSorted ? 'left' : 'right'} half ${a[sorted[0]]}..${a[sorted[1]]} is sorted (blue). ${t} is ${inside ? '' : 'not '}inside it, so go ${inside === leftSorted ? 'left' : 'right'}.`, bsView('nums', a, lo, hi, mid, sh), A.vars({ target: t, lo, hi }));
    if (inside === leftSorted) hi = mid - 1; else lo = mid + 1;
  }
  A.step(`${t} is not in the array.`, A.text('Result', -1, 'bad'));
}
A.scenario('Found after the pivot', 'nums = [4,5,6,7,0,1,2], target = 0', () => run([4, 5, 6, 7, 0, 1, 2], 0));
A.scenario('Absent', 'nums = [4,5,6,7,0,1,2], target = 3', () => run([4, 5, 6, 7, 0, 1, 2], 3));
""",
        ),
    ],
)
