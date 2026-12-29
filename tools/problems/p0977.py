"""977. Squares of a Sorted Array"""

PROBLEM = dict(
    num=977,
    slug='squares-of-a-sorted-array',
    title='Squares of a Sorted Array',
    diff='Easy',
    topic='Two Pointers',
    spec=r"""
Given a sorted array (which may contain negatives), return the squares of its values in sorted order, in O(n).

**Example**
```
[-4,-1,0,3,10] → [0,1,9,16,100],   [-7,-3,2,3,11] → [4,9,9,49,121]
```

**Constraints**
* `1 <= nums.length <= 10^4`
""",
    test=r"""
static SquaresOfSortedArray solution;

TEST(examples) {
    expectEqual({0, 1, 9, 16, 100}, solution.sortedSquares({-4, -1, 0, 3, 10}));
    expectEqual({4, 9, 9, 49, 121}, solution.sortedSquares({-7, -3, 2, 3, 11}));
}
""",
    versions=[
        dict(
            name='Square and sort',
            idea='Compute all squares and sort them.',
            approach=r"""
**Library sort.** It does not use that the input is sorted already.

* Time: **O(n log n)** — sorting.
* Space: **O(log n)** — stack of the sort, besides the result.
""",
            code=r"""
class SquaresOfSortedArray {
public:
    std::vector<int> sortedSquares(const std::vector<int>& nums) {
        std::vector<int> squares(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i) squares[i] = nums[i] * nums[i];
        std::sort(squares.begin(), squares.end());
        return squares;
    }
};
""",
            tc='nlogn',
            sc='logn',
            trace=r"""
function run(a) {
  const S = a.map(() => ''); A.step('Square each number.', A.arr('nums', a)); a.forEach((x, i) => { S[i] = x * x; A.step(`${x} · ${x} = ${x * x}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('squares', S, { hl: { [i]: 'ok' } })); }); A.step('The squares of negative numbers are in the wrong order.', A.arr('squares', S)); S.sort((x, y) => x - y); A.step('Sort them.', A.arr('Result', S));
}
A.scenario('With negative numbers', '[-4,-1,0,3,10]', () => run([-4, -1, 0, 3, 10]));
A.scenario('Only negative numbers', '[-5,-3,-2]', () => run([-5, -3, -2]));
""",
        ),
        dict(
            name='Two pointers from both ends',
            idea='The largest square is at one of the two ends; fill the result from the back with two pointers.',
            approach=r"""
**Ends hold the extremes.** Compare `|nums[l]|` and `|nums[r]|`; write the larger square at the back of the output and move that pointer.

* Time: **O(n)** — one pass.
* Space: **O(1)** — apart from the output.
""",
            code=r"""
class SquaresOfSortedArray {
public:
    std::vector<int> sortedSquares(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> out(n);
        for (int l = 0, r = n - 1, k = n - 1; k >= 0; --k) {
            int larger = std::abs(nums[l]) > std::abs(nums[r]) ? nums[l++] : nums[r--];
            out[k] = larger * larger;
        }
        return out;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length, out = new Array(n).fill(''); let l = 0, r = n - 1;
  for (let k = n - 1; k >= 0; k--) {
    const takeL = Math.abs(a[l]) > Math.abs(a[r]); const v = takeL ? a[l] : a[r];
    out[k] = v * v;
    A.step(`|${a[l]}| vs |${a[r]}|: ${v * v} is the largest remaining square; write it at position ${k}.`, A.arr('nums', a, { ptr: [[l, 'l'], [r, 'r']], hl: { [takeL ? l : r]: 'ok' } }), A.arr('squares', out, { hl: { [k]: 'ok' } }));
    if (takeL) l++; else r--;
  }
}
A.scenario('With negatives', 'nums = [-4,-1,0,3,10]', () => run([-4, -1, 0, 3, 10]));
""",
        ),
    ],
)
