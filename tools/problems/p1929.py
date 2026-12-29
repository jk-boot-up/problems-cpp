"""1929. Concatenation of Array"""

PROBLEM = dict(
    num=1929,
    slug='concatenation-of-array',
    title='Concatenation of Array',
    diff='Easy',
    topic='Array',
    spec=r"""
Return `ans` of length `2n` with `ans[i] = ans[i + n] = nums[i]`.

**Example**
```
[1,2,1]   → [1,2,1,1,2,1]
[1,3,2,1] → [1,3,2,1,1,3,2,1]
```

**Constraints**
* `1 <= n <= 1000`
""",
    test=r"""
static ConcatenationOfArray solution;

TEST(examples) {
    expectEqual({1, 2, 1, 1, 2, 1}, solution.getConcatenation({1, 2, 1}));
    expectEqual({1, 3, 2, 1, 1, 3, 2, 1}, solution.getConcatenation({1, 3, 2, 1}));
    expectEqual({9, 9}, solution.getConcatenation({9}));
}
""",
    versions=[
        dict(
            name='Write both copies',
            idea='Write each element twice: at i and at i + n.',
            approach=r"""
**Two writes per element.** Fill `ans[i]` and `ans[i + n]` in one loop.

* Time: **O(n)** — two writes per number.
* Space: **O(n)** — the output.
""",
            code=r"""
class ConcatenationOfArray {
public:
    std::vector<int> getConcatenation(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> ans(2 * n);
        for (int i = 0; i < n; ++i) ans[i] = ans[i + n] = nums[i];
        return ans;
    }
};
""",
            trace=r"""
function run(nums) {
  const n = nums.length, ans = new Array(2 * n).fill('·');
  A.step(`The answer has ${2 * n} slots.`, A.arr('nums', nums), A.arr('ans', ans));
  nums.forEach((v, i) => { ans[i] = ans[i + n] = v; A.step(`nums[${i}] = ${v} goes to positions ${i} and ${i + n}.`, A.arr('nums', nums, { hl: { [i]: 'cur' } }), A.arr('ans', ans, { hl: { [i]: 'ok', [i + n]: 'ok' } })); });
  A.step(`ans = [${ans}].`, A.arr('ans', ans));
}
A.scenario('Example', '[1,2,1]', () => run([1, 2, 1]));
""",
        ),
        dict(
            name='Copy whole blocks',
            idea='Let the library copy the array twice.',
            approach=r"""
**Block copies.** The longer array is created first, then `std::copy` writes both copies into it. For numbers it copies blocks of memory, which is faster than a loop over the elements.

* Time: **O(n)** — `2n` numbers are copied.
* Space: **O(n)** — the result.
""",
            code=r"""
class ConcatenationOfArray {
public:
    std::vector<int> getConcatenation(const std::vector<int>& nums) {
        std::vector<int> out(2 * nums.size());
        std::copy(nums.begin(), nums.end(), out.begin());
        std::copy(nums.begin(), nums.end(), out.begin() + std::ssize(nums));
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const n = a.length, O = [...a, ...a.map(() => 0)], H = (f, c) => Object.fromEntries(a.map((_, i) => [f + i, c])); A.step(`${n} numbers, so the result needs ${2 * n} places.`, A.arr('nums', a)); A.step('copyOf: a longer array that begins with nums.', A.arr('nums', a, { hl: H(0, 'cur') }), A.arr('out', O, { hl: H(0, 'ok') })); a.forEach((x, i) => (O[n + i] = x)); A.step(`arraycopy: the same block again from index ${n} on.`, A.arr('nums', a, { hl: H(0, 'cur') }), A.arr('out', O, { hl: H(n, 'ok') })); A.step('Done.', A.arr('Result', O));
}
A.scenario('Three numbers', '[1,2,1]', () => run([1, 2, 1]));
A.scenario('Five numbers', '[1,3,2,1,5]', () => run([1, 3, 2, 1, 5]));
""",
        ),
    ],
)
