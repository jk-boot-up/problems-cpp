"""2939. Maximum Xor Product"""

PROBLEM = dict(
    num=2939,
    slug='maximum-xor-product',
    title='Maximum Xor Product',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
Return the largest value of `(a XOR x) * (b XOR x)` for `0 <= x < 2^n`, modulo `10^9 + 7`.

**Example**
```
a = 12, b = 5, n = 4 → 98
a = 6, b = 7, n = 5  → 930
a = 1, b = 6, n = 3  → 12
```

**Constraints**
* `0 <= a, b < 2^50`, `0 <= n <= 50`
""",
    test=r"""
static MaximumXorProduct solution;

TEST(examples) {
    expectEqual(98, solution.maximumXorProduct(12, 5, 4));
    expectEqual(930, solution.maximumXorProduct(6, 7, 5));
    expectEqual(12, solution.maximumXorProduct(1, 6, 3));
    expectEqual(30, solution.maximumXorProduct(5, 6, 0));
}
""",
    versions=[
        dict(
            name='Try every x',
            idea='Compute the product for all 2^n values.',
            approach=r"""
**Brute force.** The products can have up to 100 bits, so they are compared as 128-bit integers. Only usable for small `n`.

* Time: **O(2^n)** — all values of `x`.
* Space: **O(1)**
""",
            code=r"""
class MaximumXorProduct {
public:
    int maximumXorProduct(long long a, long long b, int n) {
        __extension__ using Wide = unsigned __int128;  // a product of two 50-bit numbers does not fit in 64 bits
        Wide best = 0;
        for (long long x = 0; x < 1LL << n; ++x) {
            best = std::max(best, static_cast<Wide>(a ^ x) * static_cast<Wide>(b ^ x));
        }
        return static_cast<int>(best % 1'000'000'007);
    }
};
""",
            tc='exp',
            sc='1',
            trace=r"""
function run(a, b, n) {
  let m = -1; A.step(`Try x from 0 to ${2 ** n - 1}.`, A.vars({ a, b })); const T = []; for (let x = 0; x < 1 << n; x++) { const v = (a ^ x) * (b ^ x), w = v > m; m = Math.max(m, v); T.push(v); A.step(`x = ${x}: ${a ^ x} × ${b ^ x} = ${v}${w ? ', best so far' : ''}.`, A.arr('product for x', T, { hl: { [x]: w ? 'ok' : 'cur' } }), A.vars({ best: m })); } A.step(`Largest product: ${m}.`, A.text('Result', m, 'ok'));
}
A.scenario('Three bits', 'a = 1, b = 6', () => run(1, 6, 3));
""",
        ),
        dict(
            name='Decide bit by bit',
            idea='Equal bits can both become 1; different bits go to the smaller number.',
            approach=r"""
**Fixed sum, small difference.** Only the lowest `n` bits can be changed. Where both bits are equal, `x` can turn both into 1. Where they differ, exactly one number keeps a 1. The sum of the two results is then fixed, and the product is largest when they are as close as possible: from the highest bit down, give the 1 to the number that is smaller so far.

* Time: **O(n)** — one step per bit.
* Space: **O(1)**
""",
            code=r"""
class MaximumXorProduct {
public:
    int maximumXorProduct(long long a, long long b, int n) {
        long long p = (a >> n) << n, q = (b >> n) << n;
        for (int i = n - 1; i >= 0; --i) {
            long long bit = 1LL << i;
            if ((a & bit) == (b & bit)) {
                p |= bit;
                q |= bit;
            } else if (p < q) p |= bit;
            else q |= bit;
        }
        int mod = 1'000'000'007;
        return static_cast<int>(p % mod * (q % mod) % mod);
    }
};
""",
            trace=r"""
function run(a, b, n) {
  const W = Math.max(n, a.toString(2).length, b.toString(2).length), B = x => x.toString(2).padStart(W, '0'); let p = a >> n << n, q = b >> n << n; A.step(`Only the lowest ${n} bits can be changed. The others stay.`, A.chars('a', B(a)), A.chars('b', B(b)), A.vars({ p, q })); for (let i = n - 1; i >= 0; i--) { const x = a >> i & 1, y = b >> i & 1, h = c => ({ hl: { [W - 1 - i]: c } }); let t; if (x === y) { p |= 1 << i; q |= 1 << i; t = `Bit ${i} is equal (${x}): both get 1.`; } else if (p < q) { t = `Bit ${i} differs: the smaller first number (${p} < ${q}) gets the 1.`; p |= 1 << i; } else { t = `Bit ${i} differs: the second number gets the 1, as it is not larger (${q} ≤ ${p}).`; q |= 1 << i; } A.step(t, A.chars('a', B(a), h('cur')), A.chars('b', B(b), h('cur')), A.chars('first result', B(p), h('ok')), A.chars('second result', B(q), h('ok')), A.vars({ p, q })); } A.step(`${p} × ${q} = ${p * q}.`, A.text('Result', p * q, 'ok'));
}
A.scenario('Four bits', 'a = 12, b = 5', () => run(12, 5, 4));
A.scenario('High bits stay', 'a = 25, b = 6, n = 3', () => run(25, 6, 3));
""",
        ),
    ],
)
