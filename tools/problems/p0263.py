"""263. Ugly Number"""

PROBLEM = dict(
    num=263,
    slug='ugly-number',
    title='Ugly Number',
    diff='Easy',
    topic='Math',
    spec=r"""
An **ugly number** is a positive integer whose only prime factors are 2, 3 and 5. Return `true` if `n` is ugly. (1 counts as ugly.)

**Example**
```
6  → true   (2 × 3)
1  → true
14 → false  (has the factor 7)
```

**Constraints**
* `-2^31 <= n <= 2^31 - 1`
""",
    test=r"""
static UglyNumber solution;

static void check(int n, bool expected) { expectEqual(expected, solution.isUgly(n)); }

TEST(checkTable) {
    check(6, true);
    check(1, true);
    check(8, true);
    check(30, true);
    check(14, false);
    check(0, false);
    check(-6, false);
    check(7, false);
    check(2147483647, false);
}
""",
    versions=[
        dict(
            name='Find all prime factors',
            idea='Factor the number completely and look for primes above 5.',
            approach=r"""
**General factorization.** Try all divisors up to the root of the rest. A divisor above 5 that fits, or a rest above 5, means that the number is not ugly. Only the factors 2, 3 and 5 are interesting, so most of the work is unnecessary.

* Time: **O(√n)** — for a prime number; the chart shows the next larger class.
* Space: **O(1)**
""",
            code=r"""
class UglyNumber {
public:
    bool isUgly(int n) {
        if (n <= 0) return false;
        for (int p = 2; static_cast<long long>(p) * p <= n; ++p) {
            while (n % p == 0) {
                if (p > 5) return false;
                n /= p;
            }
        }
        return n <= 5;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n) {
  const F = []; A.step(`Factor ${n}.`, A.vars({ n })); if (n <= 0) return; let r = n; for (let p = 2; p * p <= r; p++) { if (r % p) { A.step(`${p} does not divide ${r}.`, A.arr('factors', F, { noIdx: true }), A.vars({ rest: r })); continue; } while (r % p === 0 && r > 1) { F.push(p); r /= p; A.step(`${p} is a factor: ${r} is left.`, A.arr('factors', F, { noIdx: true, hl: { [F.length - 1]: p > 5 ? 'bad' : 'ok' } }), A.vars({ rest: r })); if (p > 5) { A.step(`${p} is not allowed.`, A.text('Result', false, 'bad')); return; } } } const o = r <= 5; if (r > 1) F.push(r); A.step(r > 1 ? `The rest ${r} is a prime factor, too.` : 'Nothing is left.', A.arr('factors', F, { noIdx: true })); A.step(o ? 'Only 2, 3 and 5 occur.' : `${r} is not allowed.`, A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Ugly', 'n = 60', () => run(60));
A.scenario('Not ugly', 'n = 154', () => run(154));
""",
        ),
        dict(
            name='Divide out 2, 3 and 5',
            idea='Divide out every 2, 3 and 5; an ugly number is left with 1.',
            approach=r"""
**Strip the allowed factors.** Non-positive numbers are not ugly. Otherwise divide by 2 while possible, then 3, then 5. Only 1 remains if
no other prime was present.

* Time: **O(log n)** — each division at least halves… or thirds… the number.
* Space: **O(1)**.
""",
            code=r"""
class UglyNumber {
public:
    bool isUgly(int n) {
        if (n <= 0) return false;
        for (int p : std::vector<int>{2, 3, 5})
            while (n % p == 0) n /= p;
        return n == 1;
    }
};
""",
            trace=r"""
function run(n) {
  A.step(`Is ${n} ugly? Divide out every factor 2, 3 and 5 and see what is left.`, A.vars({ n }));
  let m = n;
  for (const p of [2, 3, 5]) { const before = m; let k = 0; while (m % p === 0) { m /= p; k++; } A.step(k ? `${before} has ${k} factor${k > 1 ? 's' : ''} of ${p}: ${before} → ${m}.` : `${before} is not divisible by ${p}.`, A.vars({ prime: p, left: m })); }
  A.step(m === 1 ? 'Only 1 is left: no other prime factor. Ugly.' : `${m} is left, so another prime divides ${n}. Not ugly.`, A.text('Result', String(m === 1), m === 1 ? 'ok' : 'bad'));
}
A.scenario('Ugly', 'n = 60', () => run(60));
A.scenario('Not ugly', 'n = 14', () => run(14));
""",
        ),
    ],
)
