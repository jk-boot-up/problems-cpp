"""338. Counting Bits"""

PROBLEM = dict(
    num=338,
    slug='counting-bits',
    title='Counting Bits',
    diff='Easy',
    topic='Bit Manipulation',
    spec=r"""
For every `i` in `0..n`, return the number of `1` bits in its binary representation.

**Example**
```
n = 5 → [0,1,1,2,1,2]
```

**Constraints**
* `0 <= n <= 10^5`

**Follow-up:** O(n) without a built-in bit count.
""",
    test=r"""
static CountingBits solution;

TEST(examples) {
    expectEqual({0, 1, 1}, solution.countBits(2));
    expectEqual({0, 1, 1, 2, 1, 2}, solution.countBits(5));
    expectEqual({0}, solution.countBits(0));
}
""",
    versions=[
        dict(
            name='Count each number alone',
            idea='Delete the lowest set bit until nothing is left.',
            approach=r"""
**Kernighan's trick.** `x & (x - 1)` removes the lowest one, so the loop runs once per set bit. Results of smaller numbers are not used.

* Time: **O(n log n)** — up to `log n` ones per number.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class CountingBits {
public:
    std::vector<int> countBits(int n) {
        std::vector<int> count(n + 1);
        for (int i = 0; i <= n; ++i)
            for (int x = i; x != 0; x &= x - 1) ++count[i];
        return count;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(n) {
  const C = [], w = n.toString(2).length; A.step('Remove ones until 0 is left.', A.vars({ n })); for (let i = 0; i <= n; i++) { const S = [i.toString(2).padStart(w, '0')]; let x = i, c = 0; while (x) { x &= x - 1; c++; S.push(x.toString(2).padStart(w, '0')); } C.push(c); A.step(`${i}: ${c} step${c === 1 ? '' : 's'} to 0.`, A.arr('bits', S, { noIdx: true }), A.arr('count', C, { hl: { [i]: 'ok' } })); } A.step('Done.', A.arr('Result', C));
}
A.scenario('Up to eight', 'n = 8', () => run(8));
""",
        ),
        dict(
            name='DP on i >> 1',
            idea='bits(i) = bits(i >> 1) + (i & 1): drop the last bit, which you already counted, then add it back.',
            approach=r"""
**Reuse smaller answers.** `i >> 1` is `i` without its last bit and is smaller than `i`, so `ans[i] = ans[i >> 1] + (i & 1)`.

* Time: **O(n)** — O(1) per number.
* Space: **O(1)** — apart from the output.
""",
            code=r"""
class CountingBits {
public:
    std::vector<int> countBits(int n) {
        std::vector<int> ans(n + 1);
        for (int i = 1; i <= n; ++i) ans[i] = ans[i >> 1] + (i & 1);
        return ans;
    }
};
""",
            trace=r"""
function run(n) {
  const ans = [0];
  A.step('ans[0] = 0. Every larger number reuses the answer for itself shifted right by one.', A.arr('ans', ans));
  for (let i = 1; i <= n; i++) { ans.push(ans[i >> 1] + (i & 1)); A.step(`${i} = ${i.toString(2)}: ans[${i >> 1}] (${(i >> 1).toString(2) || 0}) + last bit ${i & 1} = ${ans[i]}.`, A.arr('ans', ans, { hl: { [i]: 'ok', [i >> 1]: 'sel' } })); }
}
A.scenario('n = 8', '0..8', () => run(8));
""",
        ),
    ],
)
