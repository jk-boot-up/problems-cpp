"""34. Find First and Last Position of Element in Sorted Array"""

PROBLEM = dict(
    num=34,
    slug='find-first-and-last-position-of-element-in-sorted-array',
    title='Find First and Last Position of Element in Sorted Array',
    diff='Medium',
    topic='Binary Search',
    spec=r"""
Given a sorted array `nums`, return the first and last index of `target` as `[first, last]`, or `[-1, -1]` if it is absent. Run in
O(log n).

**Example**
```
nums = [5,7,7,8,8,10]:  target 8 → [3,4],  target 6 → [-1,-1]
```

**Constraints**
* `0 <= nums.length <= 10^5`; sorted non-decreasing.
""",
    test=r"""
static FirstAndLastPosition solution;

TEST(present) { expectEqual({3, 4}, solution.searchRange({5, 7, 7, 8, 8, 10}, 8)); }

TEST(absent) {
    expectEqual({-1, -1}, solution.searchRange({5, 7, 7, 8, 8, 10}, 6));
    expectEqual({-1, -1}, solution.searchRange({}, 0));
}

TEST(maxValue) { expectEqual({0, 1}, solution.searchRange({2147483647, 2147483647}, 2147483647)); }
""",
    versions=[
        dict(
            name='One pass',
            idea='Go through the array and note the first and the last hit.',
            approach=r"""
**Linear search.** It does not use that the array is sorted, so it also works for unsorted ones.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class FirstAndLastPosition {
public:
    std::vector<int> searchRange(const std::vector<int>& nums, int target) {
        std::vector<int> range = {-1, -1};
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (nums[i] != target) continue;
            if (range[0] < 0) range[0] = i;
            range[1] = i;
        }
        return range;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a, t) {
  const R = [-1, -1]; A.step(`Search ${t}.`, A.arr('nums', a), A.arr('range', R)); a.forEach((x, i) => { const o = x === t, f = o && R[0] < 0; if (f) R[0] = i; if (o) R[1] = i; A.step(o ? (f ? `First hit at ${i}.` : `Another hit: the last one is now ${i}.`) : `${x} is not ${t}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.arr('range', R)); }); A.step(R[0] < 0 ? 'Not found.' : `From ${R[0]} to ${R[1]}.`, A.arr('Result', R));
}
A.scenario('Present twice', 'target = 8', () => run([5, 7, 7, 8, 8, 10], 8));
A.scenario('Absent', 'target = 6', () => run([5, 7, 7, 8, 8, 10], 6));
""",
        ),
        dict(
            name='Two lower bounds',
            idea='Two lower-bound searches: the first index ≥ target, and the first index ≥ target + 1.',
            approach=r"""
**Lower bound twice.** `lower(x)` is the first index whose value is `>= x`. Then `first = lower(target)`; if it is out of range or not
equal to the target, return `[-1, -1]`. Otherwise `last = lower(target + 1) - 1`.

* Time: **O(log n)** — two binary searches.
* Space: **O(1)** — a few indices.
""",
            code=r"""
class FirstAndLastPosition {
public:
    std::vector<int> searchRange(const std::vector<int>& nums, int target) {
        int first = lower(nums, target);
        if (first == std::ssize(nums) || nums[first] != target) return {-1, -1};
        return {first, lower(nums, static_cast<long long>(target) + 1) - 1};
    }

private:
    static int lower(const std::vector<int>& nums, long long x) {
        int lo = 0, hi = std::ssize(nums);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (nums[mid] < x) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
};
""",
            trace=r"""
const bsView = (label, a, lo, hi, mid, extra = {}) => A.arr(label, a, { range: [lo, hi], ptr: [[lo, 'lo'], [hi, 'hi'], ...(mid >= 0 ? [[mid, 'mid']] : [])], hl: { ...(mid >= 0 ? { [mid]: 'cur' } : {}), ...extra } });

function run(a, t) {
  const lower = (x, name) => {
    let lo = 0, hi = a.length;
    while (lo < hi) { const mid = (lo + hi) >> 1; A.step(`${name}: mid = ${mid}, value ${a[mid]} ${a[mid] < x ? `< ${x}, so go right` : `≥ ${x}, so go left`}.`, bsView('nums', a, lo, Math.min(hi, a.length - 1), mid)); if (a[mid] < x) lo = mid + 1; else hi = mid; }
    return lo;
  };
  A.step(`Find where ${t} starts, then where ${t + 1} would start.`, A.arr('nums', a));
  const first = lower(t, `first index ≥ ${t}`);
  if (first === a.length || a[first] !== t) { A.step(`${t} is not present.`, A.text('Result', '[-1, -1]', 'bad')); return; }
  const last = lower(t + 1, `first index ≥ ${t + 1}`) - 1;
  A.step(`${t} occupies indices ${first} to ${last}.`, A.arr('nums', a, { hl: Object.fromEntries([...Array(last - first + 1).keys()].map(k => [first + k, 'ok'])) }), A.text('Result', `[${first}, ${last}]`, 'ok'));
}
A.scenario('Present twice', 'nums = [5,7,7,8,8,10], target = 8', () => run([5, 7, 7, 8, 8, 10], 8));
A.scenario('Absent', 'nums = [5,7,7,8,8,10], target = 6', () => run([5, 7, 7, 8, 8, 10], 6));
""",
        ),
    ],
)
