"""189. Rotate Array"""

PROBLEM = dict(
    num=189,
    slug='rotate-array',
    title='Rotate Array',
    diff='Medium',
    topic='Array / String',
    spec=r"""
Rotate the integer array `nums` to the right by `k` steps, in place. `k` is non-negative and may be larger than the array length.

**Example 1**
```
Input:  nums = [1,2,3,4,5,6,7], k = 3
Output: [5,6,7,1,2,3,4]
```

**Example 2**
```
Input:  nums = [-1,-100,3,99], k = 2
Output: [3,99,-1,-100]
```

**Constraints**
* `1 <= nums.length <= 10^5`
* `-2^31 <= nums[i] <= 2^31 - 1`
* `0 <= k <= 10^5`

**Follow-up:** can you do it in place with O(1) extra space?
""",
    test=r"""
static RotateArray solution;

TEST(example1) {
    std::vector<int> nums = {1, 2, 3, 4, 5, 6, 7};
    solution.rotate(nums, 3);
    expectEqual({5, 6, 7, 1, 2, 3, 4}, nums);
}

TEST(example2) {
    std::vector<int> nums = {-1, -100, 3, 99};
    solution.rotate(nums, 2);
    expectEqual({3, 99, -1, -100}, nums);
}

TEST(kLargerThanLength) {
    std::vector<int> nums = {1, 2};
    solution.rotate(nums, 3);
    expectEqual({2, 1}, nums);
}

TEST(kZero) {
    std::vector<int> nums = {1, 2, 3};
    solution.rotate(nums, 0);
    expectEqual({1, 2, 3}, nums);
}
""",
    versions=[
        dict(
            name='Extra array',
            idea='Write each value straight to its final index (i + k) % n in a copy, then copy back.',
            approach=r"""
**Copy to the target positions.** Value at `i` belongs at `(i + k) % n`. Fill a new array, then copy it back into `nums`.

* Time: **O(n)** — two linear passes.
* Space: **O(n)** — the temporary array.
""",
            code=r"""
class RotateArray {
public:
    void rotate(std::vector<int>& nums, int k) {
        int n = std::ssize(nums);
        std::vector<int> rotated(n);
        for (int i = 0; i < n; ++i) {
            rotated[(i + k) % n] = nums[i];
        }
        std::copy_n(rotated.begin(), n, nums.begin());
    }
};
""",
            trace=r"""
function run(a, k) {
  const n = a.length, out = new Array(n).fill('');
  A.step(`Each value at index i moves to index (i + ${k}) mod ${n}. Build the result in a separate array.`, A.arr('nums', a), A.arr('rotated', out));
  a.forEach((x, i) => { out[(i + k) % n] = x; A.step(`nums[${i}] = ${x} goes to index (${i} + ${k}) mod ${n} = ${(i + k) % n}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('rotated', out, { hl: { [(i + k) % n]: 'ok' } })); });
  A.step('Copy the result back into nums. It works, but needs a second array of size n.', A.arr('nums', out, { hl: out.map((_, i) => [i, 'ok']) }), A.text('Result', JSON.stringify(out), 'ok'));
}
A.scenario('Rotate by 3', 'nums = [1..7], k = 3', () => run([1, 2, 3, 4, 5, 6, 7], 3));
""",
        ),
        dict(
            name='Triple reversal',
            idea='Rotate right by k with three reversals: the whole array, then the first k, then the rest.',
            approach=r"""
**Triple reversal.** Let `k = k % n`. Reverse the whole array: the last `k` values move to the front, but in reverse order.
Then reverse the first `k` values and the remaining `n - k` values to restore their order.

* Time: **O(n)** — every element is swapped at most twice.
* Space: **O(1)** — swaps happen in place.
""",
            code=r"""
class RotateArray {
public:
    void rotate(std::vector<int>& nums, int k) {
        int n = std::ssize(nums);
        k %= n;
        reverse(nums, 0, n - 1);
        reverse(nums, 0, k - 1);
        reverse(nums, k, n - 1);
    }

private:
    static void reverse(std::vector<int>& a, int lo, int hi) {
        while (lo < hi) {
            int t = a[lo];
            a[lo++] = a[hi];
            a[hi--] = t;
        }
    }
};
""",
            trace=r"""
function run(a, k0) {
  const n = a.length, k = k0 % n;
  A.step(`Rotate right by ${k0}${k0 !== k ? `, which is the same as ${k} because rotating by ${n} changes nothing` : ''}. We use three reversals and no extra array.`, A.arr('nums', a, { hl: a.map((_, i) => [i, i >= n - k ? 'alt' : '']) }), A.vars({ k, n }));
  function rev(lo, hi, what) {
    if (lo >= hi) { A.step(`Reverse ${what}: nothing to do.`, A.arr('nums', a)); return; }
    A.step(`Reverse ${what}: indices ${lo} to ${hi}.`, A.arr('nums', a, { range: [lo, hi], ptr: [[lo, 'lo'], [hi, 'hi']] }));
    while (lo < hi) {
      [a[lo], a[hi]] = [a[hi], a[lo]];
      A.step(`Swap positions ${lo} and ${hi}.`, A.arr('nums', a, { hl: { [lo]: 'cur', [hi]: 'cur' }, ptr: [[lo, 'lo'], [hi, 'hi']] }));
      lo++; hi--;
    }
  }
  rev(0, n - 1, 'the whole array');
  A.step(`The last ${k} values are now at the front, but in reverse order.`, A.arr('nums', a, { hl: a.map((_, i) => [i, i < k ? 'alt' : '']) }));
  rev(0, k - 1, `the first ${k} values`);
  rev(k, n - 1, 'the rest');
  A.step('Each part is back in order, so the array is rotated.', A.arr('nums', a, { hl: a.map((_, i) => [i, 'ok']) }), A.text('Result', JSON.stringify(a), 'ok'));
}
A.scenario('Rotate by 3', 'nums = [1..7], k = 3', () => run([1, 2, 3, 4, 5, 6, 7], 3));
A.scenario('k larger than n', 'nums = [1,2,3], k = 4', () => run([1, 2, 3], 4));
""",
        ),
    ],
)
