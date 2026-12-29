"""1318. Minimum Flips to Make a OR b Equal to c"""

PROBLEM = dict(
    num=1318,
    slug='minimum-flips-to-make-a-or-b-equal-to-c',
    title='Minimum Flips to Make a OR b Equal to c',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
Return the minimum number of single-bit flips in `a` and `b` so that `a | b == c`.

**Example**
```
a = 2, b = 6, c = 5 → 3,   a = 4, b = 2, c = 7 → 1,   a = 1, b = 2, c = 3 → 0
```

**Constraints**
* `1 <= a, b, c <= 10^9`
""",
    test=r"""
static MinimumFlips solution;

static void flips(int a, int b, int c, int expected) { expectEqual(expected, solution.minFlips(a, b, c)); }

TEST(flipsTable) {
    flips(2, 6, 5, 3);
    flips(4, 2, 7, 1);
    flips(1, 2, 3, 0);
}
""",
    versions=[
        dict(
            name='Per-bit counting',
            idea="Bit by bit: if c's bit is 1, need one 1 among a and b; if it is 0, every 1 in a and b must be flipped.",
            approach=r"""
**Independent bits.** For each of 31 bits: if `c`'s bit is 1 and both `a`, `b` bits are 0, one flip; if `c`'s bit is 0, flip every 1 bit in `a`
and `b` there.

* Time: **O(1)** — 31 bits.
* Space: **O(1)** — a counter.
""",
            code=r"""
class MinimumFlips {
public:
    int minFlips(int a, int b, int c) {
        int flips = 0;
        for (int i = 0; i < 31; ++i) {
            int x = (a >> i) & 1, y = (b >> i) & 1, z = (c >> i) & 1;
            if (z == 1) flips += (x | y) == 0 ? 1 : 0;
            else flips += x + y;
        }
        return flips;
    }
};
""",
            trace=r"""
function run(a, b, c) {
  const W = 4, bits = v => v.toString(2).padStart(W, '0').split('');
  let flips = 0; const g = [bits(a), bits(b), bits(c)];
  A.step('Compare bit by bit. Rows: a, b, c.', A.grid('bits (high → low)', g));
  for (let i = 0; i < W; i++) {
    const x = (a >> i) & 1, y = (b >> i) & 1, z = (c >> i) & 1, col = W - 1 - i;
    const need = z ? ((x | y) ? 0 : 1) : x + y; flips += need;
    A.step(`Bit ${i}: a = ${x}, b = ${y}, c = ${z}. ${z ? ((x | y) ? 'Already has a 1.' : 'Need one 1: 1 flip.') : `Both must be 0: ${x + y} flip${x + y === 1 ? '' : 's'}.`} Total ${flips}.`, A.grid('bits (high → low)', g, { hl: { [`0,${col}`]: 'cur', [`1,${col}`]: 'cur', [`2,${col}`]: need ? 'bad' : 'ok' } }), A.vars({ flips }));
  }
  A.step(`${flips} flips.`, A.text('Result', flips, 'ok'));
}
A.scenario('a = 2, b = 6, c = 5', 'three flips', () => run(2, 6, 5));
""",
        ),
        dict(
            name='Handle all bits at once',
            idea='Find the wrong bits by one formula and count them.',
            approach=r"""
**Bit patterns.** `(a | b) ^ c` marks each wrong place, which needs at least one change. A second change is needed where `c` has a 0 but both `a` and `b` have a 1.

* Time: **O(1)** — a few processor instructions.
* Space: **O(1)**
""",
            code=r"""
class MinimumFlips {
public:
    int minFlips(int a, int b, int c) {
        return std::popcount(static_cast<unsigned>((a | b) ^ c)) + std::popcount(static_cast<unsigned>(a & b & ~c));
    }
};
""",
            tc='1',
            sc='1',
            trace=r"""
function run(a, b, c) {
  const w = Math.max(a, b, c).toString(2).length, B = v => v.toString(2).padStart(w, '0'), H = (v, k) => ({ hl: Object.fromEntries([...B(v)].map((x, i) => [i, x]).filter(p => p[1] === '1').map(p => [p[0], k])) }), n = v => B(v).replace(/0/g, '').length; A.step('The three numbers.', A.chars('a', B(a)), A.chars('b', B(b)), A.chars('c', B(c))); const o = a | b, x = o ^ c, y = a & b & ~c; A.step('Combine a and b.', A.chars('a | b', B(o)), A.chars('c', B(c))); A.step(`${n(x)} place${n(x) === 1 ? ' is' : 's are'} wrong.`, A.chars('a | b', B(o)), A.chars('c', B(c)), A.chars('wrong', B(x), H(x, 'bad'))); A.step(`${n(y)} of them need${n(y) === 1 ? 's' : ''} a second change, because both bits are 1.`, A.chars('a', B(a)), A.chars('b', B(b)), A.chars('twice', B(y), H(y, 'alt'))); A.step(`${n(x)} + ${n(y)} = ${n(x) + n(y)}.`, A.text('Result', n(x) + n(y), 'ok'));
}
A.scenario('Two bits to clear', 'a = 2, b = 6, c = 5', () => run(2, 6, 5));
A.scenario('One bit to set', 'a = 4, b = 2, c = 7', () => run(4, 2, 7));
""",
        ),
    ],
)
