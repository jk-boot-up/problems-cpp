"""704. Binary Search"""

PROBLEM = dict(
    num=704,
    slug='binary-search',
    title='Binary Search',
    diff='Easy',
    topic='Binary Search',
    spec=r"""
Given a sorted array of **distinct** integers and a `target`, return its index or `-1`, in O(log n).

**Example**
```
nums = [-1,0,3,5,9,12]:  target 9 → 4,  target 2 → -1
```

**Constraints**
* `1 <= nums.length <= 10^4`; sorted ascending and distinct.
""",
    test=r"""
static BinarySearch solution;

static void searches(int target, int expected) { expectEqual(expected, solution.search({-1, 0, 3, 5, 9, 12}, target)); }

TEST(searchesTable) {
    searches(9, 4);
    searches(2, -1);
    searches(-1, 0);
    searches(12, 5);
    searches(13, -1);
}
""",
    versions=[
        dict(
            name='Linear search',
            idea='Look at every number until the target or a larger number appears.',
            approach=r"""
**One after the other.** Since the array is sorted, the search may stop at the first larger number.

* Time: **O(n)** — one pass in the worst case.
* Space: **O(1)**
""",
            code=r"""
class BinarySearch {
public:
    int search(const std::vector<int>& nums, int target) {
        for (int i = 0; i < std::ssize(nums) && nums[i] <= target; ++i)
            if (nums[i] == target) return i;
        return -1;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a, t) {
  A.step(`Search ${t} from the left.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { const o = a[i] === t, l = a[i] > t; A.step(o ? `${t} is at ${i}.` : l ? `${a[i]} is already larger: stop.` : `${a[i]} is smaller.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : l ? 'bad' : 'sel' } })); if (o) { A.step(`Index ${i}.`, A.text('Result', i, 'ok')); return; } if (l) break; } A.step('Not found.', A.text('Result', -1, 'bad'));
}
A.scenario('Present', 'target = 9', () => run([-1, 0, 3, 5, 9, 12], 9));
A.scenario('Absent', 'target = 2', () => run([-1, 0, 3, 5, 9, 12], 2));
""",
        ),
        dict(
            name='Classic binary search',
            idea='Compare with the middle value and discard the half that cannot contain the target.',
            approach=r"""
**Closed interval.** Keep `[lo, hi]`; compare `nums[mid]` with the target and move `lo = mid + 1` or `hi = mid - 1`. Use
`lo + (hi - lo) / 2` so the sum cannot overflow.

* Time: **O(log n)** — the range halves each step.
* Space: **O(1)** — three indices.
""",
            code=r"""
class BinarySearch {
public:
    int search(const std::vector<int>& nums, int target) {
        int lo = 0, hi = std::ssize(nums) - 1;
        while (lo <= hi) {
            int mid = std::midpoint(lo, hi);
            if (nums[mid] == target) return mid;
            if (nums[mid] < target) lo = mid + 1;
            else hi = mid - 1;
        }
        return -1;
    }
};
""",
            trace=r"""
function run(a, t) {
  let lo = 0, hi = a.length - 1;
  A.step(`Look for ${t} in the sorted array.`, A.arr('nums', a, { range: [lo, hi] }));
  while (lo <= hi) {
    const mid = (lo + hi) >> 1;
    if (a[mid] === t) { A.step(`nums[${mid}] = ${t}. Found.`, A.arr('nums', a, { hl: { [mid]: 'ok' } }), A.text('Result', mid, 'ok')); return; }
    A.step(`mid = ${mid}: ${a[mid]} is ${a[mid] < t ? 'smaller, so discard the left half' : 'larger, so discard the right half'}.`, A.arr('nums', a, { range: [lo, hi], ptr: [[lo, 'lo'], [hi, 'hi'], [mid, 'mid']], hl: { [mid]: 'cur' } }));
    if (a[mid] < t) lo = mid + 1; else hi = mid - 1;
  }
  A.step('The range is empty, so the target is not present.', A.text('Result', -1, 'bad'));
}
A.scenario('Found', 'target = 9', () => run([-1, 0, 3, 5, 9, 12], 9));
A.scenario('Missing', 'target = 2', () => run([-1, 0, 3, 5, 9, 12], 2));
""",
        ),
    ],
)
