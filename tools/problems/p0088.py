"""88. Merge Sorted Array"""

PROBLEM = dict(
    num=88,
    slug='merge-sorted-array',
    title='Merge Sorted Array',
    diff='Easy',
    topic='Array / String',
    spec=r"""
You get two integer arrays `nums1` and `nums2`, both sorted in non-decreasing order, plus two counts `m` and `n`.
Only the first `m` values of `nums1` are real; its last `n` slots hold `0` as placeholders. `nums2` holds exactly `n` values.

Merge `nums2` into `nums1` **in place** so that `nums1` becomes one sorted array of length `m + n`. The method returns nothing.

**Example 1**
```
Input:  nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3
Output: nums1 = [1,2,2,3,5,6]
```

**Example 2**
```
Input:  nums1 = [0], m = 0, nums2 = [1], n = 1
Output: nums1 = [1]
```

**Constraints**
* `nums1.length == m + n`, `nums2.length == n`
* `0 <= m, n <= 200`, `1 <= m + n <= 200`
* `-10^9 <= nums1[i], nums2[j] <= 10^9`
""",
    test=r"""
static MergeSortedArray solution;

TEST(mergesInterleavedValues) {
    std::vector<int> nums1 = {1, 2, 3, 0, 0, 0};
    solution.merge(nums1, 3, {2, 5, 6}, 3);
    expectEqual({1, 2, 2, 3, 5, 6}, nums1);
}

TEST(emptySecondArray) {
    std::vector<int> nums1 = {1};
    solution.merge(nums1, 1, {}, 0);
    expectEqual({1}, nums1);
}

TEST(emptyFirstArray) {
    std::vector<int> nums1 = {0};
    solution.merge(nums1, 0, {1}, 1);
    expectEqual({1}, nums1);
}

TEST(allOfSecondAreSmaller) {
    std::vector<int> nums1 = {4, 5, 6, 0, 0, 0};
    solution.merge(nums1, 3, {1, 2, 3}, 3);
    expectEqual({1, 2, 3, 4, 5, 6}, nums1);
}
""",
    versions=[
        dict(
            name='Copy and sort',
            idea='Copy nums2 into the empty tail of nums1, then sort the whole array.',
            approach=r"""
**Copy, then sort.** The last `n` slots of `nums1` are free, so copy `nums2` there and call `std::sort`.
Simple and correct, but it ignores that both inputs are already sorted.

* Time: **O((m + n) log(m + n))** — the sort dominates.
* Space: **O(log(m + n))** — the recursion stack of the sort on primitives.
""",
            code=r"""
class MergeSortedArray {
public:
    void merge(std::vector<int>& nums1, int m, const std::vector<int>& nums2, int n) {
        std::copy_n(nums2.begin(), n, nums1.begin() + m);
        std::sort(nums1.begin(), nums1.end());
    }
};
""",
            tc='nlogn',
            sc='log',
            trace=r"""
function run(a, m, b) {
  A.step('nums1 has free slots at the end. Copy nums2 into them.', A.arr('nums1', a, { hl: a.map((_, i) => [i, i >= m ? 'dim' : '']) }), A.arr('nums2', b));
  b.forEach((x, j) => { a[m + j] = x; A.step(`Copy ${x} into slot ${m + j}.`, A.arr('nums1', a, { hl: { [m + j]: 'sel' } }), A.arr('nums2', b, { hl: { [j]: 'cur' } })); });
  a.sort((x, y) => x - y);
  A.step('Sort the whole array. The sort does not use the fact that both halves were already sorted, so it costs O(n log n).', A.arr('nums1', a, { hl: a.map((_, i) => [i, 'ok']) }), A.text('Result', JSON.stringify(a), 'ok'));
}
A.scenario('Interleaved values', 'nums1 = [1,2,3,_,_,_], nums2 = [2,5,6]', () => run([1, 2, 3, 0, 0, 0], 3, [2, 5, 6]));
""",
        ),
        dict(
            name='Three pointers from the back',
            idea='Fill nums1 from the back with the larger of the two current tails, so nothing unread is overwritten.',
            approach=r"""
**Three pointers, writing from the back.** `i` points at the last real value of `nums1`, `j` at the last value of `nums2`,
and `k` at the last slot of `nums1`. At every step copy the larger of `nums1[i]` and `nums2[j]` into `nums1[k]`, then move
the pointer you copied from, and `k`, one step left. Writing from the back means we only ever overwrite slots we have already read.
When `nums2` runs out, the rest of `nums1` is already in place.

* Time: **O(m + n)** — every slot of nums1 is written exactly once.
* Space: **O(1)** — only three index variables.
""",
            code=r"""
class MergeSortedArray {
public:
    void merge(std::vector<int>& nums1, int m, const std::vector<int>& nums2, int n) {
        int i = m - 1, j = n - 1, k = m + n - 1;
        while (j >= 0) {
            if (i >= 0 && nums1[i] > nums2[j]) {
                nums1[k--] = nums1[i--];
            } else {
                nums1[k--] = nums2[j--];
            }
        }
    }
};
""",
            trace=r"""
function run(a, m, b) {
  const n = b.length;
  let i = m - 1, j = n - 1, k = m + n - 1;
  const view = (h1 = {}, h2 = {}) => [A.arr('nums1', a, { ptr: [[i, 'i'], [k, 'k']], hl: Object.assign(Object.fromEntries(a.map((_, x) => [x, x >= m && x > k ? '' : x >= m ? 'dim' : ''])), h1) }), A.arr('nums2', b, { ptr: [[j, 'j']], hl: h2 }), A.vars({ i, j, k })];
  A.step('We merge from the back. i marks the last real value of nums1, j the end of nums2, and k the last free slot.', view());
  while (j >= 0) {
    if (i >= 0 && a[i] > b[j]) {
      A.step(`Compare ${a[i]} and ${b[j]}. ${a[i]} is larger, so it belongs in slot ${k}.`, view({ [i]: 'cur', [k]: 'sel' }, { [j]: 'cur' }));
      a[k] = a[i]; i--; k--;
      A.step(`Placed ${a[k + 1]}. Move i and k one step left.`, view({ [k + 1]: 'ok' }));
    } else {
      A.step(i >= 0 ? `Compare ${a[i]} and ${b[j]}. ${b[j]} is at least as large, so it belongs in slot ${k}.` : `nums1 has no values left to compare, so copy ${b[j]} into slot ${k}.`, view(i >= 0 ? { [i]: 'cur', [k]: 'sel' } : { [k]: 'sel' }, { [j]: 'cur' }));
      a[k] = b[j]; j--; k--;
      A.step(`Placed ${a[k + 1]}. Move j and k one step left.`, view({ [k + 1]: 'ok' }));
    }
  }
  A.step('nums2 is used up. Whatever remains in nums1 is already in place, so the merge is complete.', A.arr('nums1', a, { hl: a.map((_, x) => [x, 'ok']) }), A.text('Result', JSON.stringify(a), 'ok'));
}
A.scenario('Interleaved values', 'nums1 = [1,2,3,_,_,_], nums2 = [2,5,6]', () => run([1, 2, 3, 0, 0, 0], 3, [2, 5, 6]));
A.scenario('nums2 all smaller', 'nums1 = [4,5,6,_,_,_], nums2 = [1,2,3]', () => run([4, 5, 6, 0, 0, 0], 3, [1, 2, 3]));
A.scenario('Edge: nums1 empty', 'm = 0, nums2 = [1]', () => run([0], 0, [1]));
""",
        ),
    ],
)
