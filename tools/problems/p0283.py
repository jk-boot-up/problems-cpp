"""283. Move Zeroes"""

PROBLEM = dict(
    num=283,
    slug='move-zeroes',
    title='Move Zeroes',
    diff='Easy',
    topic='Two Pointers',
    spec=r"""
Move all `0`s in `nums` to the end **in place**, keeping the relative order of the non-zero values.

**Example**
```
[0,1,0,3,12] → [1,3,12,0,0]
```

**Constraints**
* `1 <= nums.length <= 10^4`
""",
    test=r"""
static MoveZeroes solution;

TEST(example) {
    std::vector<int> a = {0, 1, 0, 3, 12};
    solution.moveZeroes(a);
    expectEqual({1, 3, 12, 0, 0}, a);
}

TEST(noZeros) {
    std::vector<int> a = {1, 2};
    solution.moveZeroes(a);
    expectEqual({1, 2}, a);
}
""",
    versions=[
        dict(
            name='Copy to a second array',
            idea='Collect the other numbers in order; the rest of a new array is zero anyway.',
            approach=r"""
**Extra array.** Write all numbers except zeros one after the other into a new array, then copy it back.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the second array.
""",
            code=r"""
class MoveZeroes {
public:
    void moveZeroes(std::vector<int>& nums) {
        std::vector<int> result(nums.size());
        int k = 0;
        for (int x : nums)
            if (x != 0) result[k++] = x;
        std::copy_n(result.begin(), std::ssize(nums), nums.begin());
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const R = a.map(() => 0); let k = 0; A.step('A new array contains only zeros.', A.arr('nums', a), A.arr('result', R)); a.forEach((x, i) => { if (x) R[k++] = x; A.step(x ? `Write ${x} to index ${k - 1}.` : 'Skip the zero.', A.arr('nums', a, { hl: { [i]: x ? 'cur' : 'bad' } }), A.arr('result', R, { hl: x ? { [k - 1]: 'ok' } : {} })); }); A.step('Copy everything back.', A.arr('Result', R));
}
A.scenario('Two zeros', '[0,1,0,3,12]', () => run([0, 1, 0, 3, 12]));
A.scenario('Zeros at the end already', '[4,2,0,0]', () => run([4, 2, 0, 0]));
""",
        ),
        dict(
            name='Swap with write pointer',
            idea='Swap each non-zero value forward to the write pointer; zeros drift to the back.',
            approach=r"""
**Read/write pointers.** `k` is where the next non-zero belongs. For each non-zero `nums[i]`, swap it with `nums[k]` and advance `k`.

* Time: **O(n)** — one pass.
* Space: **O(1)** — in place.
""",
            code=r"""
class MoveZeroes {
public:
    void moveZeroes(std::vector<int>& nums) {
        int k = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (nums[i] != 0) {
                int t = nums[k];
                nums[k++] = nums[i];
                nums[i] = t;
            }
        }
    }
};
""",
            trace=r"""
function run(a) {
  let k = 0;
  A.step('k marks where the next non-zero value goes.', A.arr('nums', a, { ptr: [[0, 'i,k']] }));
  for (let i = 0; i < a.length; i++) {
    if (a[i] !== 0) { [a[k], a[i]] = [a[i], a[k]]; A.step(`${a[k]} is non-zero: swap it to index ${k}.`, A.arr('nums', a, { ptr: [[i, 'i'], [k + 1 < a.length ? k + 1 : k, 'k']], hl: { [k]: 'ok', [i]: i !== k ? 'alt' : 'ok' } })); k++; }
    else A.step(`Index ${i} is 0. Leave it; it will be swapped back later.`, A.arr('nums', a, { ptr: [[i, 'i'], [k, 'k']], hl: { [i]: 'dim' } }));
  }
  A.step('All non-zero values are at the front in their original order.', A.arr('nums', a, { hl: a.map((v, i) => [i, v ? 'ok' : 'dim']) }));
}
A.scenario('Classic', 'nums = [0,1,0,3,12]', () => run([0, 1, 0, 3, 12]));
""",
        ),
    ],
)
