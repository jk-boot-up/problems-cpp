"""215. Kth Largest Element in an Array"""

PROBLEM = dict(
    num=215,
    slug='kth-largest-element-in-an-array',
    title='Kth Largest Element in an Array',
    diff='Medium',
    topic='Heap',
    spec=r"""
Return the `k`-th largest element of `nums` (in sorted order, not the k-th distinct value). Can you solve it without sorting?

**Example**
```
nums = [3,2,1,5,6,4], k = 2        → 5
nums = [3,2,3,1,2,4,5,5,6], k = 4  → 4
```

**Constraints**
* `1 <= k <= nums.length <= 10^5`; `-10^4 <= nums[i] <= 10^4`
""",
    test=r"""
static KthLargest solution;

TEST(examples) {
    expectEqual(5, solution.findKthLargest(lvalue(std::vector<int>{3, 2, 1, 5, 6, 4}), 2));
    expectEqual(4, solution.findKthLargest(lvalue(std::vector<int>{3, 2, 3, 1, 2, 4, 5, 5, 6}), 4));
}

TEST(duplicates) { expectEqual(1, solution.findKthLargest(lvalue(std::vector<int>{1, 1, 1, 1}), 3)); }

TEST(randomAgainstSort) {
    Random rnd(3);
    std::vector<int> a(2000);
    for (int& v : a) v = rnd.nextInt(-100, 100);
    std::vector<int> sorted = a;
    std::sort(sorted.begin(), sorted.end());
    for (int k : {1, 7, 1000, 2000}) expectEqual(sorted[sorted.size() - k], solution.findKthLargest(a, k));
}
""",
    versions=[
        dict(
            name='Sort',
            idea='Sort and read index n − k.',
            approach=r"""
**Sort.** `std::sort` then return `nums[n - k]`.

* Time: **O(n log n)** — sorting.
* Space: **O(log n)** — the sort's recursion stack (on a copy).
""",
            code=r"""
class KthLargest {
public:
    int findKthLargest(const std::vector<int>& nums, int k) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        return a[std::ssize(a) - k];
    }
};
""",
            tc='nlogn',
            sc='log',
            trace=r"""
function run(nums, k) {
  const s = nums.slice().sort((x, y) => x - y);
  A.step('Sort everything.', A.arr('nums', nums), A.arr('sorted', s));
  A.step(`The ${k}th largest is at index ${s.length - k}: ${s[s.length - k]}. Sorting did far more work than needed.`, A.arr('sorted', s, { hl: { [s.length - k]: 'ok' } }), A.text('Result', s[s.length - k], 'ok'));
}
A.scenario('k = 2', 'nums = [3,2,1,5,6,4]', () => run([3, 2, 1, 5, 6, 4], 2));
""",
        ),
        dict(
            name='Min-heap of size k',
            idea='Keep the k largest values seen so far in a min-heap; its top is the k-th largest.',
            approach=r"""
**Bounded heap.** Push each value; when the heap holds more than `k` values, pop the smallest. At the end the heap's minimum is the
k-th largest.

* Time: **O(n log k)** — n pushes on a heap of size k.
* Space: **O(k)** — the heap.
""",
            code=r"""
class KthLargest {
public:
    int findKthLargest(const std::vector<int>& nums, int k) {
        std::priority_queue<int, std::vector<int>, std::greater<>> heap;
        for (int x : nums) {
            heap.push(x);
            if (std::ssize(heap) > k) heap.pop();
        }
        return heap.top();
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(nums, k) {
  const heap = [];
  nums.forEach((x, i) => {
    heap.push(x); heap.sort((a, b) => a - b);
    let dropped = null; if (heap.length > k) dropped = heap.shift();
    A.step(`Add ${x}.${dropped !== null ? ` The heap has more than ${k} values, so drop the smallest, ${dropped}.` : ''}`, A.arr('nums', nums, { hl: { [i]: 'cur' } }), A.arr(`min-heap (keeps the ${k} largest)`, heap, { hl: { 0: 'alt' } }));
  });
  A.step(`The top of the heap, ${heap[0]}, is the ${k}th largest.`, A.text('Result', heap[0], 'ok'));
}
A.scenario('k = 2', 'nums = [3,2,1,5,6,4]', () => run([3, 2, 1, 5, 6, 4], 2));
""",
        ),
        dict(
            name='Quickselect',
            idea='Quickselect: partition around a pivot and recurse only into the side that holds the k-th largest.',
            approach=r"""
**Quickselect with a random pivot.** The k-th largest is at index `n - k` in sorted order. Partition the range around a random pivot
(three-way, so many duplicates stay fast); if the target index falls in the "equal" block, done; otherwise continue in the left or
right part only.

* Time: **O(n)** — on average, since each round keeps about half of the range (worst case O(n²)).
* Space: **O(1)** — partitioning is in place and the loop is iterative.
""",
            code=r"""
class KthLargest {
    std::mt19937 random{std::random_device{}()};

public:
    int findKthLargest(const std::vector<int>& nums, int k) {
        std::vector<int> a = nums;
        int target = std::ssize(a) - k, lo = 0, hi = std::ssize(a) - 1;
        while (true) {
            int pivot = a[lo + std::uniform_int_distribution<int>(0, hi - lo)(random)];
            int lt = lo, i = lo, gt = hi;  // a[lo..lt-1] < pivot, a[lt..i-1] == pivot, a[gt+1..hi] > pivot
            while (i <= gt) {
                if (a[i] < pivot) swap(a, lt++, i++);
                else if (a[i] > pivot) swap(a, i, gt--);
                else ++i;
            }
            if (target < lt) hi = lt - 1;
            else if (target > gt) lo = gt + 1;
            else return pivot;
        }
    }

private:
    static void swap(std::vector<int>& a, int i, int j) { std::swap(a[i], a[j]); }
};
""",
            trace=r"""
function run(nums, k) {
  const a = nums.slice(), target = a.length - k; let lo = 0, hi = a.length - 1, round = 0;
  A.step(`The ${k}th largest value sits at index ${target} once sorted. Partition around a pivot and keep only the side containing index ${target}.`, A.arr('nums', a, { ptr: [[target, 'target']] }));
  const pivots = [5, 3, 2, 4, 1, 6];
  while (true) {
    const pivot = a.slice(lo, hi + 1).includes(pivots[round % pivots.length]) ? pivots[round % pivots.length] : a[lo]; round++;
    let lt = lo, i = lo, gt = hi;
    while (i <= gt) { if (a[i] < pivot) { [a[lt], a[i]] = [a[i], a[lt]]; lt++; i++; } else if (a[i] > pivot) { [a[i], a[gt]] = [a[gt], a[i]]; gt--; } else i++; }
    const hl = {}; for (let t = lo; t <= hi; t++) hl[t] = t < lt ? 'sel' : t > gt ? 'alt' : 'cur';
    A.step(`Pivot ${pivot}: smaller values to the left (blue), equal in the middle (orange), larger to the right (purple).`, A.arr('nums', a, { range: [lo, hi], ptr: [[target, 'target']], hl }));
    if (target < lt) { hi = lt - 1; A.step(`Index ${target} is in the smaller part. Discard everything else.`, A.arr('nums', a, { range: [lo, hi], ptr: [[target, 'target']] })); }
    else if (target > gt) { lo = gt + 1; A.step(`Index ${target} is in the larger part. Discard everything else.`, A.arr('nums', a, { range: [lo, hi], ptr: [[target, 'target']] })); }
    else { A.step(`Index ${target} falls in the pivot's block, so the ${k}th largest is ${pivot}.`, A.arr('nums', a, { hl: { [target]: 'ok' } }), A.text('Result', pivot, 'ok')); return; }
  }
}
A.scenario('k = 2', 'nums = [3,2,1,5,6,4]', () => run([3, 2, 1, 5, 6, 4], 2));
A.scenario('With duplicates', 'nums = [3,2,3,1,2,4,5,5,6], k = 4', () => run([3, 2, 3, 1, 2, 4, 5, 5, 6], 4));
""",
        ),
    ],
)
