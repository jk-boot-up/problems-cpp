"""342. Power of Four"""

PROBLEM = dict(
    num=342,
    slug='power-of-four',
    title='Power of Four',
    diff='Easy',
    topic='Bit Manipulation',
    spec=r"""
Return `true` if `n` is a power of four.

**Example**
```
16 → true
5  → false
1  → true
```

**Constraints**
* `-2^31 <= n <= 2^31 - 1`
""",
    test=r"""
static PowerOfFour solution;

static void check(int n, bool expected) { expectEqual(expected, solution.isPowerOfFour(n)); }

TEST(checkTable) {
    check(1, true);
    check(4, true);
    check(16, true);
    check(1073741824, true);
    check(2, false);
    check(8, false);
    check(5, false);
    check(0, false);
    check(-4, false);
    check(INT_MIN, false);
}
""",
    versions=[
        dict(
            name='Divide by four',
            idea='Divide as long as possible and look at the rest.',
            approach=r"""
**Direct test.** A power of four consists only of factors 4, so 1 must be left at the end. Zero and negative numbers are excluded first.

* Time: **O(log n)** — at most 15 divisions.
* Space: **O(1)**
""",
            code=r"""
class PowerOfFour {
public:
    bool isPowerOfFour(int n) {
        if (n <= 0) return false;
        while (n % 4 == 0) n /= 4;
        return n == 1;
    }
};
""",
            tc='logn',
            sc='1',
            trace=r"""
function run(n) {
  A.step(`Is ${n} a power of four?`, A.vars({ n })); while (n % 4 === 0) { A.step(`${n} / 4 = ${n / 4}.`, A.vars({ n: n / 4 })); n /= 4; } A.step(`${n} is not divisible by 4.`, A.vars({ n })); A.step(n === 1 ? 'Only 1 is left: a power of four.' : `${n} is left: no power of four.`, A.text('Result', n === 1, n === 1 ? 'ok' : 'bad'));
}
A.scenario('Power of four', 'n = 64', () => run(64));
A.scenario('Only a power of two', 'n = 32', () => run(32));
""",
        ),
        dict(
            name='Single bit at an even position',
            idea='A power of four is a power of two whose single 1-bit sits at an even position.',
            approach=r"""
**Two bit tests.** `n > 0 && (n & (n - 1)) == 0` checks for a single 1-bit. Powers of four have it at bit 0, 2, 4, …, so it must also
overlap the mask `0x55555555` (binary `…0101`).

* Time: **O(1)** — a few bit operations.
* Space: **O(1)**.
""",
            code=r"""
class PowerOfFour {
public:
    bool isPowerOfFour(int n) { return n > 0 && (n & (n - 1)) == 0 && (n & 0x55555555) != 0; }
};
""",
            trace=r"""
function run(n) {
  const bits = v => (v >>> 0).toString(2).padStart(8, '0').slice(-8);
  A.step(`Is ${n} a power of four? Look at its bits.`, A.chars(`${n}`, bits(n)));
  const single = n > 0 && (n & (n - 1)) === 0;
  A.step(single ? 'Exactly one bit is set, so it is a power of two.' : 'It is not a power of two, so it cannot be a power of four.', A.chars(`${n}`, bits(n)), A.vars({ 'n & (n − 1)': n > 0 ? n & (n - 1) : '—' }));
  const even = (n & 0x55555555) !== 0;
  A.step(`The mask 0x55555555 has 1s at even positions (…01010101). ${n} & mask = ${n & 0x55555555}.`, A.chars('mask (low byte)', bits(0x55)), A.chars(`${n}`, bits(n), { hl: Object.fromEntries([...bits(n)].map((b, i) => [i, b === '1' ? (((7 - i) % 2 === 0) ? 'ok' : 'bad') : ''])) }));
  const ans = single && even;
  A.step(ans ? 'The bit is at an even position: a power of four.' : single ? 'The bit is at an odd position: a power of two but not of four.' : 'Not a power of four.', A.text('Result', String(ans), ans ? 'ok' : 'bad'));
}
A.scenario('Power of four', 'n = 16', () => run(16));
A.scenario('Only a power of two', 'n = 8', () => run(8));
""",
        ),
    ],
)
