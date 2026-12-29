"""2523. Closest Prime Numbers in Range"""

PROBLEM = dict(
    num=2523,
    slug='closest-prime-numbers-in-range',
    title='Closest Prime Numbers in Range',
    diff='Medium',
    topic='Number Theory',
    spec=r"""
Return the two primes `num1 < num2` in `[left, right]` with the smallest difference; for ties, the pair with the smallest `num1`. If there are fewer than two primes, return `[-1,-1]`.

**Example**
```
left = 10, right = 19 → [11,13]
left = 4, right = 6   → [-1,-1]
```

**Constraints**
* `1 <= left <= right <= 10^6`
""",
    test=r"""
static ClosestPrimes solution;

TEST(examples) {
    expectEqual({11, 13}, solution.closestPrimes(10, 19));
    expectEqual({-1, -1}, solution.closestPrimes(4, 6));
    expectEqual({2, 3}, solution.closestPrimes(1, 1000000));
    expectEqual({29, 31}, solution.closestPrimes(19, 31));
    expectEqual({-1, -1}, solution.closestPrimes(1, 1));
}
""",
    versions=[
        dict(
            name='Test each number',
            idea='Divide each number of the range by all candidates up to its square root.',
            approach=r"""
**Stop early.** A distance of 1 (only 2 and 3) or 2 cannot be beaten by a later pair, so the search can stop there. Such twin primes are frequent; most ranges end after a few numbers.

* Time: **O(L · √R)** — `L` numbers in the range, if no twins appear.
* Space: **O(1)**
""",
            code=r"""
class ClosestPrimes {
public:
    std::vector<int> closestPrimes(int left, int right) {
        std::vector<int> best = {-1, -1};
        int last = -1;
        for (int x = std::max(2, left); x <= right; ++x) {
            if (!isPrime(x)) continue;
            if (last > 0 && (best[0] < 0 || x - last < best[1] - best[0])) best = {last, x};
            if (best[0] > 0 && best[1] - best[0] <= 2) break;
            last = x;
        }
        return best;
    }

private:
    bool isPrime(int x) {
        for (int d = 2; d * d <= x; ++d)
            if (x % d == 0) return false;
        return true;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(l, r) {
  let q = -1, b = null; const N = [...Array(r - l + 1).keys()].map(i => l + i), H = {}; A.step('Test the numbers one after another.', A.arr('numbers', N, { noIdx: true })); for (let x = Math.max(2, l); x <= r; x++) { let d = 2; while (d * d <= x && x % d) d++; const p = d * d > x; H[x - l] = p ? 'ok' : 'bad'; let t = `${x} is divisible by ${d}.`; if (p) { t = `${x} is prime.`; if (q > 0) { t += ` Distance to ${q}: ${x - q}.`; if (!b || x - q < b[1] - b[0]) b = [q, x]; } q = x; } A.step(t, A.arr('numbers', N, { noIdx: true, hl: H }), A.vars({ best: b ? b.join(', ') : '–' })); if (b && b[1] - b[0] <= 2) { A.step('No later pair can be closer: stop.', A.arr('numbers', N, { noIdx: true, hl: H })); break; } } A.step(b ? `Closest primes: ${b.join(' and ')}.` : 'There are fewer than two primes.', A.arr('Result', b || [-1, -1]));
}
A.scenario('Stops at twin primes', 'left = 10, right = 19', () => run(10, 19));
A.scenario('No pair', 'left = 4, right = 6', () => run(4, 6));
""",
        ),
        dict(
            name='Sieve of Eratosthenes',
            idea='Find all primes up to the right border at once and compare neighbours.',
            approach=r"""
**Sieve.** Cross out the multiples of each prime, starting at its square. Then walk through the range, remember the last prime and compare. Only neighbouring primes can be closest.

* Time: **O(R log log R)** — the sieve up to `R = right`.
* Space: **O(R)** — one mark per number.
""",
            code=r"""
class ClosestPrimes {
public:
    std::vector<int> closestPrimes(int left, int right) {
        std::vector<bool> composite(right + 1);
        for (int p = 2; p * p <= right; ++p)
            if (!composite[p])
                for (int m = p * p; m <= right; m += p) composite[m] = true;
        std::vector<int> best = {-1, -1};
        int last = -1;
        for (int x = std::max(2, left); x <= right; ++x) {
            if (composite[x]) continue;
            if (last > 0 && (best[0] < 0 || x - last < best[1] - best[0])) best = {last, x};
            last = x;
        }
        return best;
    }
};
""",
            trace=r"""
function run(l, r) {
  const N = [...Array(r - 1).keys()].map(i => i + 2), C = {}; const V = h => A.arr('numbers', N, { noIdx: true, hl: { ...Object.fromEntries(Object.keys(C).map(x => [x - 2, 'bad'])), ...h } }); A.step(`Write down the numbers from 2 to ${r}.`, V({})); for (let p = 2; p * p <= r; p++) { if (C[p]) continue; for (let m = p * p; m <= r; m += p) C[m] = 1; A.step(`Cross out the multiples of ${p}, starting at ${p * p}.`, V({ [p - 2]: 'ok' })); } let q = -1, b = null; for (let x = Math.max(2, l); x <= r; x++) { if (C[x]) continue; const n = q > 0 && (!b || x - q < b[1] - b[0]); if (n) b = [q, x]; A.step(q < 0 ? `First prime in the range: ${x}.` : `${x} − ${q} = ${x - q}${n ? ', the closest so far' : ''}.`, V({ [x - 2]: 'cur', ...(q > 0 ? { [q - 2]: 'alt' } : {}) }), A.vars({ best: b ? b.join(', ') : '–' })); q = x; } A.step(b ? `Closest primes: ${b.join(' and ')}.` : 'There are fewer than two primes.', A.arr('Result', b || [-1, -1]));
}
A.scenario('Primes 10 to 19', 'left = 10, right = 19', () => run(10, 19));
A.scenario('Later pair is closer', 'left = 19, right = 31', () => run(19, 31));
""",
        ),
    ],
)
