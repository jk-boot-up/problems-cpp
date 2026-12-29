"""1920. Build Array from Permutation"""

PROBLEM = dict(
    num=1920,
    slug='build-array-from-permutation',
    title='Build Array from Permutation',
    diff='Easy',
    topic='Array',
    spec=r"""
`nums` is a permutation of `0 … n-1`. Return the array with `ans[i] = nums[nums[i]]`.

**Example**
```
[0,2,1,5,3,4] → [0,1,2,4,5,3]
[5,0,1,2,3,4] → [4,5,0,1,2,3]
```

**Constraints**
* `1 <= n <= 1000`; follow-up: no extra array
""",
    test=r"""
static ArrayFromPermutation solution;

TEST(examples) {
    expectEqual({0, 1, 2, 4, 5, 3}, solution.buildArray({0, 2, 1, 5, 3, 4}));
    expectEqual({4, 5, 0, 1, 2, 3}, solution.buildArray({5, 0, 1, 2, 3, 4}));
    expectEqual({0}, solution.buildArray({0}));
}
""",
    versions=[
        dict(
            name='New array',
            idea='Read twice and write the result into a second array.',
            approach=r"""
**Direct translation.** The input stays unchanged, so nothing can be overwritten too early.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the result array.
""",
            code=r"""
class ArrayFromPermutation {
public:
    std::vector<int> buildArray(const std::vector<int>& nums) {
        std::vector<int> ans(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i) ans[i] = nums[nums[i]];
        return ans;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const R = a.map(() => ''); A.step('Follow each value once more.', A.arr('nums', a)); a.forEach((x, i) => { R[i] = a[x]; A.step(`nums[${i}] = ${x}, nums[${x}] = ${a[x]}.`, A.arr('nums', a, { hl: { [x]: 'alt', [i]: 'cur' } }), A.arr('ans', R, { hl: { [i]: 'ok' } })); }); A.step('Done.', A.arr('Result', R));
}
A.scenario('Mixed permutation', '6 numbers', () => run([0, 2, 1, 5, 3, 4]));
""",
        ),
        dict(
            name='Two values in one cell',
            idea='All values are below n, so each cell can hold the old and the new value at the same time.',
            approach=r"""
**Encoding.** Store `old + n · new`. The old value is the remainder modulo `n`, also after a cell was changed. In a second pass, dividing by `n` leaves the new value.

* Time: **O(n)** — two passes.
* Space: **O(1)** — the input array is changed.
""",
            code=r"""
class ArrayFromPermutation {
public:
    std::vector<int> buildArray(std::vector<int> nums) {
        int n = std::ssize(nums);
        for (int i = 0; i < n; ++i) nums[i] += n * (nums[nums[i]] % n);
        for (int i = 0; i < n; ++i) nums[i] /= n;
        return nums;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length; a = a.slice(); A.step(`Every value is below ${n}.`, A.arr('nums', a)); for (let i = 0; i < n; i++) { const o = a[i], j = o, v = a[j] % n; a[i] += n * v; A.step(`Index ${i}: the new value is ${v}, from index ${j}. Store ${o} + ${n} · ${v} = ${a[i]}.`, A.arr('nums', a, { hl: { [j]: 'alt', [i]: 'cur' } })); } const b = a.map(x => Math.floor(x / n)); A.step(`Divide everything by ${n}.`, A.arr('nums', b)); A.step('Done.', A.arr('Result', b, { hl: Object.fromEntries(b.map((_, i) => [i, 'ok'])) }));
}
A.scenario('Mixed permutation', '6 numbers', () => run([0, 2, 1, 5, 3, 4]));
A.scenario('Rotation', '5 numbers', () => run([4, 0, 1, 2, 3]));
""",
        ),
    ],
)
