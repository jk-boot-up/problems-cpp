"""371. Sum of Two Integers"""

PROBLEM = dict(
    num=371,
    slug='sum-of-two-integers',
    title='Sum of Two Integers',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
Return `a + b` without using the `+` or `-` operators.

**Example**
```
1 + 2 = 3,   2 + 3 = 5,   -1 + 1 = 0
```

**Constraints**
* `-1000 <= a, b <= 1000`
""",
    test=r"""
static SumOfTwoIntegers solution;

static void sums(int a, int b, int expected) { expectEqual(expected, solution.getSum(a, b)); }

TEST(sumsTable) {
    sums(1, 2, 3);
    sums(2, 3, 5);
    sums(-1, 1, 0);
    sums(-12, -8, -20);
    sums(1000, -999, 1);
}
""",
    versions=[
        dict(
            name='Add bit by bit',
            idea='A full adder handles the 32 places from the right.',
            approach=r"""
**Like in hardware.** For two bits and the carry, the sum bit is their XOR. The new carry is 1 if at least two of the three are 1. The mask moves to the left by a shift. Negative numbers work by themselves because of the two's complement.

* Time: **O(1)** — always 32 steps.
* Space: **O(1)**
""",
            code=r"""
class SumOfTwoIntegers {
public:
    int getSum(int a, int b) {
        int sum = 0, carry = 0;
        for (int mask = 1; mask != 0; mask <<= 1) {
            int x = a & mask, y = b & mask;
            sum |= x ^ y ^ carry;
            carry = ((x & y) | (x & carry) | (y & carry)) << 1;
        }
        return sum;
    }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(a, b, w) {
  const B = v => (v >>> 0).toString(2).padStart(32, '0').slice(-w), S = new Array(w).fill(' '); let c = 0; A.step(`The last ${w} places of both numbers.`, A.chars(`a = ${a}`, B(a)), A.chars(`b = ${b}`, B(b))); for (let i = 0; i < w; i++) { const x = (a >> i) & 1, y = (b >> i) & 1, s = x ^ y ^ c, n = (x & y) | (x & c) | (y & c), k = w - 1 - i; S[k] = String(s); A.step(`Place ${i}: ${x}, ${y} and carry ${c} give ${s}, new carry ${n}.`, A.chars(`a = ${a}`, B(a), { hl: { [k]: 'cur' } }), A.chars(`b = ${b}`, B(b), { hl: { [k]: 'cur' } }), A.chars('sum', S, { hl: { [k]: 'ok' } }), A.vars({ carry: n })); c = n; } A.step(`The other places continue in the same way: ${(a + b) | 0}.`, A.text('Result', (a + b) | 0, 'ok'));
}
A.scenario('Positive numbers', '7 + 9', () => run(7, 9, 6));
A.scenario('Negative number', '-3 + 5', () => run(-3, 5, 6));
""",
        ),
        dict(
            name='XOR and carry',
            idea='XOR adds without carries, AND shifted left gives the carries; repeat until no carry remains.',
            approach=r"""
**Binary addition.** `a ^ b` is the sum ignoring carries; `(a & b) << 1` is the carry. Replace `a` with the partial sum and `b` with the
carry until the carry is 0. Two's complement makes negative numbers work too (C++20 defines shifting a negative number this way).

* Time: **O(1)** — at most 32 iterations.
* Space: **O(1)** — two ints.
""",
            code=r"""
class SumOfTwoIntegers {
public:
    int getSum(int a, int b) {
        while (b != 0) {
            int carry = (a & b) << 1;
            a ^= b;
            b = carry;
        }
        return a;
    }
};
""",
            trace=r"""
function run(a, b) {
  const bits = v => ((v >>> 0) & 0xff).toString(2).padStart(8, '0').split('');
  A.step(`Add ${a} and ${b} using only bit operations (low 8 bits shown).`, A.arr('a', bits(a), { noIdx: true }), A.arr('b', bits(b), { noIdx: true }));
  while (b !== 0) {
    const carry = (a & b) << 1; a ^= b; b = carry;
    A.step(`XOR gives the sum without carries: ${a}. AND shifted left gives the carries: ${b}.`, A.arr('partial sum', bits(a), { noIdx: true, hl: Object.fromEntries(bits(a).map((c, i) => [i, c === '1' ? 'sel' : ''])) }), A.arr('carry', bits(b), { noIdx: true, hl: Object.fromEntries(bits(b).map((c, i) => [i, c === '1' ? 'alt' : ''])) }));
  }
  A.step(`No carries remain. The sum is ${a}.`, A.text('Result', a, 'ok'));
}
A.scenario('2 + 3', 'a = 2, b = 3', () => run(2, 3));
A.scenario('7 + 9', 'a = 7, b = 9', () => run(7, 9));
""",
        ),
    ],
)
