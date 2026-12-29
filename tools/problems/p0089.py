"""89. Gray Code"""

PROBLEM = dict(
    num=89,
    slug='gray-code',
    title='Gray Code',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
Return any `n`-bit Gray code sequence: `2^n` integers starting at 0, each appearing once, where consecutive values (and the last and first)
differ in exactly one bit.

**Example**
```
n = 2 → [0,1,3,2],   n = 1 → [0,1]
```

**Constraints**
* `1 <= n <= 16`
""",
    test=r"""
static GrayCode solution;

TEST(examples) {
    expectEqual({0, 1, 3, 2}, solution.grayCode(2));
    expectEqual({0, 1}, solution.grayCode(1));
}

TEST(oneBitApart) {
    std::vector<int> g = solution.grayCode(10);
    expectEqual(1024, std::ssize(asSet(g)));
    for (int i = 0; i < std::ssize(g); ++i)
        expectEqual(1, std::popcount(static_cast<unsigned>(g[i] ^ g[(i + 1) % std::ssize(g)])));
}
""",
    versions=[
        dict(
            name='Mirror the list',
            idea='Append the codes in reverse order with one more bit.',
            approach=r"""
**Doubling.** The last code and its mirrored copy differ only in the new bit, and so do the first and the last of the whole list. Inside both halves, the neighbours differ in one bit as before.

* Time: **O(2ⁿ)** — one step per code.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class GrayCode {
public:
    std::vector<int> grayCode(int n) {
        std::vector<int> codes = {0};
        for (int bit = 1; bit < 1 << n; bit <<= 1)
            for (int i = std::ssize(codes) - 1; i >= 0; --i) codes.push_back(codes[i] | bit);
        return codes;
    }
};
""",
            tc='exp',
            sc='1',
            trace=r"""
function run(n) {
  const C = [0], f = x => x.toString(2).padStart(n, '0'); A.step('Begin with 0.', A.arr('codes', C.map(f))); for (let b = 1; b < 1 << n; b <<= 1) { const m = C.length; for (let i = m - 1; i >= 0; i--) { C.push(C[i] | b); A.step(`Take ${f(C[i])} and set the new bit: ${f(C.at(-1))}.`, A.arr('codes', C.map(f), { hl: { [i]: 'sel', [C.length - 1]: 'ok' } })); } } A.step(`${C.length} codes.`, A.arr('Result', C));
}
A.scenario('Three bits', 'n = 3', () => run(3));
A.scenario('Two bits', 'n = 2', () => run(2));
""",
        ),
        dict(
            name='Formula i ^ (i >> 1)',
            idea='The i-th Gray code is i XOR (i >> 1); consecutive codes differ in exactly one bit.',
            approach=r"""
**Binary-reflected Gray code.** `g(i) = i ^ (i >> 1)`. Going from `i` to `i + 1` flips a run of low bits; the XOR with the shifted value
cancels all but one of those flips.

* Time: **O(2ⁿ)** — one formula per code.
* Space: **O(1)** — apart from the output.
""",
            code=r"""
class GrayCode {
public:
    std::vector<int> grayCode(int n) {
        std::vector<int> out;
        for (int i = 0; i < (1 << n); ++i) out.push_back(i ^ (i >> 1));
        return out;
    }
};
""",
            trace=r"""
function run(n) {
  const rows = [];
  for (let i = 0; i < 1 << n; i++) {
    const g = i ^ (i >> 1), bits = g.toString(2).padStart(n, '0'), prev = rows.length ? rows[rows.length - 1] : null;
    rows.push(bits.split(''));
    const changed = prev ? prev.findIndex((c, t) => c !== bits[t]) : -1;
    A.step(`i = ${i}: ${i} XOR ${i >> 1} = ${g} (${bits}).${prev ? ` Only bit ${n - 1 - changed} changed.` : ''}`, A.grid('Gray codes', rows, { hl: changed >= 0 ? { [`${rows.length - 1},${changed}`]: 'ok' } : {} }));
  }
}
A.scenario('n = 3', 'eight codes', () => run(3));
""",
        ),
    ],
)
