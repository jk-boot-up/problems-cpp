"""4. Median of Two Sorted Arrays"""

PROBLEM = dict(
    num=4,
    slug='median-of-two-sorted-arrays',
    title='Median of Two Sorted Arrays',
    diff='Hard',
    topic='Binary Search',
    spec=r"""
Given two sorted arrays `nums1` (size `m`) and `nums2` (size `n`), return the **median** of all `m + n` values, in O(log(m + n)).

**Example 1**
```
Input:  nums1 = [1,3], nums2 = [2]
Output: 2.0
```

**Example 2**
```
Input:  nums1 = [1,2], nums2 = [3,4]
Output: 2.5
```

**Constraints**
* `0 <= m, n <= 1000`; `1 <= m + n <= 2000`
""",
    test=r"""
static MedianOfTwoSortedArrays solution;

TEST(odd) { expectEqual(2.0, solution.findMedianSortedArrays({1, 3}, {2})); }

TEST(even) { expectEqual(2.5, solution.findMedianSortedArrays({1, 2}, {3, 4})); }

TEST(oneEmpty) { expectEqual(3.0, solution.findMedianSortedArrays({}, {1, 3, 5})); }

TEST(interleaved) { expectEqual(4.5, solution.findMedianSortedArrays({1, 3, 5, 7}, {2, 4, 6, 8})); }
""",
    versions=[
        dict(
            name='Merge until the middle',
            idea='Walk both arrays like a merge, stopping once the middle position is reached.',
            approach=r"""
**Partial merge.** Advance two pointers, always taking the smaller head, until `(m + n) / 2 + 1` values have been taken; keep the last
two taken values to compute the median.

* Time: **O(m + n)** — about half of all values are visited.
* Space: **O(1)** — two pointers and two remembered values.
""",
            code=r"""
class MedianOfTwoSortedArrays {
public:
    double findMedianSortedArrays(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        int total = std::ssize(nums1) + std::ssize(nums2), i = 0, j = 0, prev = 0, cur = 0;
        for (int k = 0; k <= total / 2; ++k) {
            prev = cur;
            if (j >= std::ssize(nums2) || (i < std::ssize(nums1) && nums1[i] <= nums2[j])) cur = nums1[i++];
            else cur = nums2[j++];
        }
        return total % 2 == 1 ? cur : (prev + static_cast<double>(cur)) / 2;
    }
};
""",
            trace=r"""
function run(a, b) {
  const total = a.length + b.length; let i = 0, j = 0, prev = 0, cur = 0;
  for (let k = 0; k <= total >> 1; k++) {
    prev = cur;
    const fromA = j >= b.length || (i < a.length && a[i] <= b[j]);
    cur = fromA ? a[i++] : b[j++];
    A.step(`Merged position ${k}: take ${cur} from ${fromA ? 'nums1' : 'nums2'}.`, A.arr('nums1', a, { hl: Object.fromEntries([...Array(i).keys()].map(t => [t, 'ok'])) }), A.arr('nums2', b, { hl: Object.fromEntries([...Array(j).keys()].map(t => [t, 'ok'])) }), A.vars({ prev, cur }));
  }
  const med = total % 2 ? cur : (prev + cur) / 2;
  A.step(`The middle is reached. Median = ${med}.`, A.text('Result', med, 'ok'));
}
A.scenario('Even total', 'nums1 = [1,2], nums2 = [3,4]', () => run([1, 2], [3, 4]));
""",
        ),
        dict(
            name='Binary search on the partition',
            idea='Binary-search a cut in the shorter array so that the left halves of both arrays hold exactly the smaller half of all values.',
            approach=r"""
**Partition search.** Make `A` the shorter array. Choose `i` elements from `A` and `j = (m + n + 1) / 2 - i` from `B` for the left half.
The cut is right when `A[i-1] <= B[j]` and `B[j-1] <= A[i]` (missing neighbours count as ±∞). If `A[i-1]` is too big, move `i` left;
otherwise move it right. The median comes from the largest value on the left and the smallest on the right.

* Time: **O(log min(m, n))** — binary search over the shorter array.
* Space: **O(1)** — a few indices.
""",
            code=r"""
class MedianOfTwoSortedArrays {
public:
    double findMedianSortedArrays(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        std::vector<int> a = std::ssize(nums1) <= std::ssize(nums2) ? nums1 : nums2;
        std::vector<int> b = a == nums1 ? nums2 : nums1;
        int m = std::ssize(a), n = std::ssize(b), half = (m + n + 1) / 2, lo = 0, hi = m;
        while (true) {
            int i = std::midpoint(lo, hi), j = half - i;
            int aLeft = i == 0 ? INT_MIN : a[i - 1];
            int aRight = i == m ? INT_MAX : a[i];
            int bLeft = j == 0 ? INT_MIN : b[j - 1];
            int bRight = j == n ? INT_MAX : b[j];
            if (aLeft <= bRight && bLeft <= aRight) {
                int leftMax = std::max(aLeft, bLeft);
                if ((m + n) % 2 == 1) return leftMax;
                return (leftMax + static_cast<double>(std::min(aRight, bRight))) / 2;
            }
            if (aLeft > bRight) hi = i - 1;
            else lo = i + 1;
        }
    }
};
""",
            trace=r"""
function run(x, y) {
  const [a, b] = x.length <= y.length ? [x, y] : [y, x];
  const m = a.length, n = b.length, half = (m + n + 1) >> 1; let lo = 0, hi = m;
  A.step(`Search for a cut in the shorter array A. The left side must hold ${half} of the ${m + n} values.`, A.arr('A (shorter)', a), A.arr('B', b));
  while (true) {
    const i = (lo + hi) >> 1, j = half - i;
    const al = i ? a[i - 1] : -Infinity, ar = i < m ? a[i] : Infinity, bl = j ? b[j - 1] : -Infinity, br = j < n ? b[j] : Infinity;
    const f = v => (v === Infinity ? '+∞' : v === -Infinity ? '−∞' : v);
    const ok = al <= br && bl <= ar;
    const ha = Object.fromEntries(a.map((_, k) => [k, k < i ? 'sel' : 'alt'])), hb = Object.fromEntries(b.map((_, k) => [k, k < j ? 'sel' : 'alt']));
    A.step(`Take ${i} from A and ${j} from B for the left side (blue). Check: ${f(al)} ≤ ${f(br)} and ${f(bl)} ≤ ${f(ar)}? ${ok ? 'Yes, the cut is correct.' : al > br ? `No: ${f(al)} is too big, so take fewer from A.` : `No: ${f(bl)} is too big, so take more from A.`}`, A.arr('A (shorter)', a, { hl: ha, ptr: [[Math.min(i, m - 1), i < m ? 'cut' : 'cut→']] }), A.arr('B', b, { hl: hb, ptr: [[Math.min(j, n - 1), j < n ? 'cut' : 'cut→']] }));
    if (ok) {
      const lm = Math.max(al, bl), med = (m + n) % 2 ? lm : (lm + Math.min(ar, br)) / 2;
      A.step((m + n) % 2 ? `The total count is odd, so the median is the largest value on the left: ${lm}.` : `The total count is even, so the median is (${lm} + ${Math.min(ar, br)}) / 2 = ${med}.`, A.text('Result', med, 'ok'));
      return;
    }
    if (al > br) hi = i - 1; else lo = i + 1;
  }
}
A.scenario('Even total', 'nums1 = [1,3,5,7], nums2 = [2,4,6,8,9,10]', () => run([1, 3, 5, 7], [2, 4, 6, 8, 9, 10]));
A.scenario('Odd total', 'nums1 = [1,3], nums2 = [2]', () => run([1, 3], [2]));
""",
        ),
    ],
)
