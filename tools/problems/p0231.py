"""231. Power of Two"""

PROBLEM = dict(
    num=231,
    slug='power-of-two',
    title='Power of Two',
    diff='Easy',
    topic='Bit Manipulation',
    spec=r"""
Return `true` if `n` is a power of two, that is `n == 2^x` for some integer `x >= 0`.

**Example**
```
1  → true   (2^0)
16 → true
3  → false
```

**Constraints**
* `-2^31 <= n <= 2^31 - 1`
""",
    test=r"""
static PowerOfTwo solution;

static void check(int n, bool expected) { expectEqual(expected, solution.isPowerOfTwo(n)); }

TEST(checkTable) {
    check(1, true);
    check(2, true);
    check(16, true);
    check(1073741824, true);
    check(3, false);
    check(0, false);
    check(-16, false);
    check(INT_MIN, false);
    check(2147483647, false);
}
""",
    versions=[
        dict(
            name='Halve repeatedly',
            idea='Divide by 2 as long as the number is even; 1 must be left.',
            approach=r"""
**Direct test.** Every power of two consists only of factors 2. Zero must be excluded, because it stays even forever.

* Time: **O(log n)** — at most 31 divisions.
* Space: **O(1)**
""",
            code=r"""
class PowerOfTwo {
public:
    bool isPowerOfTwo(int n) {
        if (n <= 0) return false;
        while (n % 2 == 0) n /= 2;
        return n == 1;
    }
};
""",
            tc='logn',
            sc='1',
            trace=r"""
function run(n) {
  A.step(`Is ${n} a power of two?`, A.vars({ n })); if (n <= 0) { A.step('Powers of two are positive.', A.vars({ n })); A.step('No.', A.vars({ n })); A.step('Not a power of two.', A.text('Result', false, 'bad')); return; } while (n % 2 === 0) { A.step(`${n} is even: ${n} / 2 = ${n / 2}.`, A.vars({ n: n / 2 })); n /= 2; } A.step(`${n} is odd.`, A.vars({ n })); A.step(n === 1 ? 'Only 1 is left: a power of two.' : `The factor ${n} is left: no power of two.`, A.text('Result', n === 1, n === 1 ? 'ok' : 'bad'));
}
A.scenario('Power', 'n = 16', () => run(16));
A.scenario('No power', 'n = 12', () => run(12));
""",
        ),
        dict(
            name='Clear the lowest set bit',
            idea='A power of two has exactly one 1-bit, and n & (n − 1) clears the lowest 1-bit.',
            approach=r"""
**One bit.** Powers of two are positive and have a single 1-bit. Subtracting 1 turns that bit off and every bit below it on, so
`n & (n - 1)` is 0 exactly for powers of two (and for 0, which the `n > 0` check excludes).

* Time: **O(1)** — one bit operation.
* Space: **O(1)**.
""",
            code=r"""
class PowerOfTwo {
public:
    bool isPowerOfTwo(int n) { return n > 0 && (n & (n - 1)) == 0; }
};
""",
            trace=r"""
function run(n) {
  const bits = v => (v >>> 0).toString(2).padStart(8, '0').slice(-8);
  A.step(`Is ${n} a power of two? Look at its bits.`, A.chars(`${n} in binary`, bits(n)));
  if (n <= 0) { A.step(`${n} is not positive, so it cannot be a power of two.`, A.text('Result', 'false', 'bad')); return; }
  A.step(`n − 1 = ${n - 1}: the lowest 1-bit becomes 0 and the bits below it become 1.`, A.chars(`${n}`, bits(n)), A.chars(`${n - 1}`, bits(n - 1)));
  const and = n & (n - 1);
  A.step(`n & (n − 1) = ${and}.`, A.chars('n & (n − 1)', bits(and), { hl: Object.fromEntries([...bits(and)].map((b, i) => [i, b === '1' ? 'bad' : 'ok'])) }));
  A.step(and === 0 ? 'Nothing left, so there was only one 1-bit: a power of two.' : 'Bits remain, so there was more than one 1-bit.', A.text('Result', String(and === 0), and === 0 ? 'ok' : 'bad'));
}
A.scenario('Power', 'n = 16', () => run(16));
A.scenario('Not a power', 'n = 12', () => run(12));
""",
        ),
    ],
)
