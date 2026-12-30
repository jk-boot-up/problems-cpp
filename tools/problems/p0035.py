"""35. Search Insert Position"""

PROBLEM = dict(
    num=35,
    slug='search-insert-position',
    title='Search Insert Position',
    diff='Easy',
    topic='Binary Search',
    spec=r"""
Given a sorted array of **distinct** integers and a `target`, return the index of `target` if present, otherwise the index where it
would be inserted to keep the order. Run in O(log n).

**Example**
```
nums = [1,3,5,6]:  target 5 → 2,  target 2 → 1,  target 7 → 4
```

**Constraints**
* `1 <= nums.length <= 10^4`; sorted and distinct.
""",
    test=r"""
static SearchInsertPosition solution;

static void finds(int target, int expected) { expectEqual(expected, solution.searchInsert({1, 3, 5, 6}, target)); }

TEST(findsTable) {
    finds(5, 2);
    finds(2, 1);
    finds(7, 4);
    finds(0, 0);
    finds(1, 0);
    finds(6, 3);
}
""",
    versions=[
        dict(
            name='Linear search',
            idea='Stop at the first number that is not smaller than the target.',
            approach=r"""
**One rule for both cases.** This place is the target itself or its insertion position. If all numbers are smaller, the position is behind the end.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class SearchInsertPosition {
public:
    int searchInsert(const std::vector<int>& nums, int target) {
        for (int i = 0; i < std::ssize(nums); ++i)
            if (nums[i] >= target) return i;
        return std::ssize(nums);
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a, t) {
  A.step(`Search the first number that is at least ${t}.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { const o = a[i] >= t; A.step(o ? `${a[i]} is ${a[i] === t ? 'the target' : `larger than ${t}: insert here`}.` : `${a[i]} is smaller.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad' } })); if (o) { A.step(`Position ${i}.`, A.text('Result', i, 'ok')); return; } } A.step(`All are smaller: position ${a.length}.`, A.text('Result', a.length, 'ok'));
}
A.scenario('Present', 'target = 5', () => run([1, 3, 5, 6], 5));
A.scenario('Between two numbers', 'target = 7', () => run([1, 3, 5, 6, 8, 10], 7));
A.scenario('Behind the end', 'target = 9', () => run([1, 3, 5, 6], 9));
""",
        ),
        dict(
            name='Lower-bound binary search',
            idea='Binary search for the first index whose value is at least the target.',
            approach=r"""
**Lower bound.** Search `[lo, hi)` with `hi = n`. If `nums[mid] < target`, the answer is right of `mid`; otherwise it is `mid` or
to its left. When `lo == hi`, that is the first index with `nums[i] >= target`.

* Time: **O(log n)** — the range halves each step.
* Space: **O(1)** — two indices.
""",
            code=r"""
class SearchInsertPosition {
public:
    int searchInsert(const std::vector<int>& nums, int target) {
        int lo = 0, hi = std::ssize(nums);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (nums[mid] < target) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
};
""",
            trace=r"""
const bsView = (label, a, lo, hi, mid, extra = {}) => A.arr(label, a, { range: [lo, hi], ptr: [[lo, 'lo'], [hi, 'hi'], ...(mid >= 0 ? [[mid, 'mid']] : [])], hl: { ...(mid >= 0 ? { [mid]: 'cur' } : {}), ...extra } });

function run(a, t) {
  let lo = 0, hi = a.length;
  A.step(`Find the first index whose value is at least ${t}. The search range is [lo, hi).`, A.arr('nums', a), A.vars({ target: t, lo, hi }));
  while (lo < hi) {
    const mid = (lo + hi) >> 1;
    const right = a[mid] < t;
    A.step(`mid = ${mid}: ${a[mid]} ${right ? `< ${t}, so the answer is to the right` : `≥ ${t}, so the answer is mid or to the left`}.`, bsView('nums', a, lo, Math.min(hi, a.length - 1), mid), A.vars({ target: t, lo, hi }));
    if (right) lo = mid + 1; else hi = mid;
  }
  A.step(lo < a.length && a[lo] === t ? `Found ${t} at index ${lo}.` : `${t} is not present; it would be inserted at index ${lo}.`, A.arr('nums', a, { ptr: [[Math.min(lo, a.length - 1), lo < a.length ? 'insert' : 'end']], hl: lo < a.length ? { [lo]: 'ok' } : {} }), A.text('Result', lo, 'ok'));
}
A.scenario('Present', 'nums = [1,3,5,6], target = 5', () => run([1, 3, 5, 6], 5));
A.scenario('Insert in the middle', 'nums = [1,3,5,6,8,10], target = 7', () => run([1, 3, 5, 6, 8, 10], 7));
A.scenario('Edge: past the end', 'nums = [1,3,5,6], target = 7', () => run([1, 3, 5, 6], 7));
""",
        ),
    ],
)
