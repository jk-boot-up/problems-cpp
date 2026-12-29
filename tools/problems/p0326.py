"""326. Power of Three"""

PROBLEM = dict(
    num=326,
    slug='power-of-three',
    title='Power of Three',
    diff='Easy',
    topic='Math',
    spec=r"""
Return `true` if `n` is a power of three (`n == 3^x` for some integer `x >= 0`).

**Example**
```
27 → true
0  → false
-1 → false
45 → false
```

**Constraints**
* `-2^31 <= n <= 2^31 - 1`
""",
    test=r"""
static PowerOfThree solution;

static void check(int n, bool expected) { expectEqual(expected, solution.isPowerOfThree(n)); }

TEST(checkTable) {
    check(1, true);
    check(3, true);
    check(27, true);
    check(1162261467, true);
    check(0, false);
    check(-1, false);
    check(-27, false);
    check(45, false);
    check(6, false);
    check(2147483647, false);
}
""",
    versions=[
        dict(
            name='Repeated division',
            idea='Divide by 3 while it divides evenly; a power of three ends at 1.',
            approach=r"""
**Loop.** For positive `n`, divide by 3 while `n % 3 == 0`, then check `n == 1`.

* Time: **O(log n)** — at most 19 divisions.
* Space: **O(1)**.
""",
            code=r"""
class PowerOfThree {
public:
    bool isPowerOfThree(int n) {
        if (n <= 0) return false;
        while (n % 3 == 0) n /= 3;
        return n == 1;
    }
};
""",
            tc='log',
            sc='1',
            trace=r"""
function run(n) {
  A.step(`Start with ${n}.`, A.vars({ n }));
  let m = n;
  while (m > 0 && m % 3 === 0) { A.step(`${m} is divisible by 3 → ${m / 3}.`, A.vars({ n: m / 3 })); m /= 3; }
  A.step(`${m} is not divisible by 3.`, A.vars({ n: m }));
  A.step(m === 1 ? 'We reached 1: a power of three.' : `We stopped at ${m}, not 1.`, A.text('Result', String(m === 1), m === 1 ? 'ok' : 'bad'));
}
A.scenario('Power', 'n = 27', () => run(27));
""",
        ),
        dict(
            name='Divisor of 3^19',
            idea='3^19 is the largest power of three in an int, and its only divisors are smaller powers of three.',
            approach=r"""
**One modulo.** `3^19 = 1162261467` is the biggest power of three that fits in an `int`. Since 3 is prime, the positive divisors of
`3^19` are exactly `3^0 … 3^19`. So `n` is a power of three iff `n > 0` and `1162261467 % n == 0`.

* Time: **O(1)** — one division with remainder.
* Space: **O(1)**.
""",
            code=r"""
class PowerOfThree {
public:
    bool isPowerOfThree(int n) { return n > 0 && 1162261467 % n == 0; }
};
""",
            trace=r"""
function run(n) {
  const BIG = 1162261467;
  A.step(`Is ${n} a power of three? The largest power of three in an int is 3^19 = ${BIG}.`, A.vars({ n, '3^19': BIG }));
  if (n <= 0) { A.step(`${n} is not positive, so it is not a power of three.`, A.text('Result', 'false', 'bad')); return; }
  A.step('3 is prime, so the only numbers dividing 3^19 evenly are 3^0, 3^1, …, 3^19.', A.arr('powers of 3', [1, 3, 9, 27, 81, 243, '…', BIG]));
  const r = BIG % n;
  A.step(`${BIG} mod ${n} = ${r}.`, A.vars({ remainder: r }));
  A.step(r === 0 ? `${n} divides 3^19, so it is a power of three.` : `${n} does not divide 3^19, so it has some other factor.`, A.text('Result', String(r === 0), r === 0 ? 'ok' : 'bad'));
}
A.scenario('Power', 'n = 27', () => run(27));
A.scenario('Not a power', 'n = 45', () => run(45));
""",
        ),
    ],
)
