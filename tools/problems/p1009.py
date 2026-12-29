"""1009. Complement of Base 10 Integer"""

PROBLEM = dict(
    num=1009,
    slug='complement-of-base-10-integer',
    title='Complement of Base 10 Integer',
    diff='Easy',
    topic='Bit Manipulation',
    spec=r"""
The complement flips every bit of a number's binary representation (without leading zeros). Return the complement of `n`.

**Example**
```
5 (101) → 2 (010),   7 (111) → 0,   10 (1010) → 5 (0101),   0 → 1
```

**Constraints**
* `0 <= n < 10^9`
""",
    test=r"""
static ComplementOfBase10 solution;

static void complements(int n, int expected) { expectEqual(expected, solution.bitwiseComplement(n)); }

TEST(complementsTable) {
    complements(5, 2);
    complements(7, 0);
    complements(10, 5);
    complements(0, 1);
    complements(1, 0);
}
""",
    versions=[
        dict(
            name='Turn each bit around',
            idea='Read the bits from the right and build the opposite number.',
            approach=r"""
**Bit by bit.** Each 0 adds its place value to the result, each 1 adds nothing. The loop runs at least once, so 0 correctly becomes 1.

* Time: **O(log n)** — one step per bit.
* Space: **O(1)**
""",
            code=r"""
class ComplementOfBase10 {
public:
    int bitwiseComplement(int n) {
        int out = 0, place = 1;
        do {
            if (n % 2 == 0) out += place;
            n /= 2;
            place *= 2;
        } while (n > 0);
        return out;
    }
};
""",
            tc='logn',
            sc='1',
            trace=r"""
function run(n) {
  const b = n.toString(2), O = Array(b.length).fill(' '); let s = 0; A.step(`${n} in binary.`, A.chars('n', b)); for (let i = b.length - 1, p = 1; i >= 0; i--, p *= 2) { const z = b[i] === '0'; if (z) s += p; O[i] = z ? '1' : '0'; A.step(z ? `0 becomes 1: add ${p}.` : '1 becomes 0: add nothing.', A.chars('n', b, { hl: { [i]: 'cur' } }), A.chars('out', O, { hl: { [i]: z ? 'ok' : 'sel' } }), A.vars({ value: s })); } A.step(`${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Four bits', 'n = 10', () => run(10));
A.scenario('Zero', 'n = 0', () => run(0));
""",
        ),
        dict(
            name='All-ones mask',
            idea="XOR n with a mask of 1s as long as n's binary representation.",
            approach=r"""
**Mask.** Build `mask = 1, 11, 111, …` until it covers `n`; the answer is `n ^ mask` (for `n = 0`, the mask is `1`).

* Time: **O(log n)** — one step per bit.
* Space: **O(1)** — one mask.
""",
            code=r"""
class ComplementOfBase10 {
public:
    int bitwiseComplement(int n) {
        int mask = 1;
        while (mask < n) mask = (mask << 1) | 1;
        return n ^ mask;
    }
};
""",
            trace=r"""
function run(n) {
  let mask = 1;
  while (mask < n) mask = (mask << 1) | 1;
  const w = Math.max(1, n.toString(2).length), b = v => v.toString(2).padStart(w, '0').split('');
  A.step(`${n} in binary is ${n.toString(2)}. Build a mask of ${w} ones: ${mask.toString(2)}.`, A.arr('n', b(n), { noIdx: true }), A.arr('mask', b(mask), { noIdx: true, hl: Object.fromEntries(b(mask).map((_, i) => [i, 'alt'])) }));
  A.step(`XOR flips every bit: ${b(n ^ mask).join('')} = ${n ^ mask}.`, A.arr('n XOR mask', b(n ^ mask), { noIdx: true, hl: Object.fromEntries(b(n ^ mask).map((c, i) => [i, c === '1' ? 'ok' : 'dim'])) }), A.text('Result', n ^ mask, 'ok'));
}
A.scenario('n = 10', '1010 → 0101', () => run(10));
""",
        ),
    ],
)
