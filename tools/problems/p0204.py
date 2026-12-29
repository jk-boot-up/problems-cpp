"""204. Count Primes"""

PROBLEM = dict(
    num=204,
    slug='count-primes',
    title='Count Primes',
    diff='Medium',
    topic='Math',
    spec=r"""
Return the number of prime numbers **strictly less than** `n`.

**Example**
```
10 → 4    (2, 3, 5, 7)
0  → 0
1  → 0
```

**Constraints**
* `0 <= n <= 5 * 10^6`
""",
    test=r"""
static CountPrimes solution;

static void counts(int n, int expected) { expectEqual(expected, solution.countPrimes(n)); }

TEST(countsTable) {
    counts(0, 0);
    counts(1, 0);
    counts(2, 0);
    counts(3, 1);
    counts(10, 4);
    counts(11, 4);
    counts(12, 5);
    counts(100, 25);
    counts(10000, 1229);
}
""",
    versions=[
        dict(
            name='Trial division',
            idea='Test each number for a divisor up to its square root.',
            approach=r"""
**Trial division.** For each `x < n`, try divisors `2..√x`. Simple, but every number pays for its own test.

* Time: **O(n√n)** — up to `√x` divisions for each `x`.
* Space: **O(1)**.
""",
            code=r"""
class CountPrimes {
public:
    int countPrimes(int n) {
        int count = 0;
        for (int x = 2; x < n; ++x)
            if (isPrime(x)) ++count;
        return count;
    }

private:
    bool isPrime(int x) {
        for (int d = 2; static_cast<long long>(d) * d <= x; ++d)
            if (x % d == 0) return false;
        return true;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(n) {
  const nums = Array.from({ length: n }, (_, i) => i), hl = { 0: 'dim', 1: 'dim' };
  A.step(`Test every number below ${n} on its own.`, A.arr('numbers', nums, { hl }));
  let count = 0;
  for (let x = 2; x < n; x++) {
    let d = 2; while (d * d <= x && x % d) d++;
    const prime = d * d > x; if (prime) count++; hl[x] = prime ? 'ok' : 'bad';
    A.step(prime ? `${x}: no divisor up to √${x}, so it is prime.` : `${x} is divisible by ${d}.`, A.arr('numbers', nums, { hl, ptr: { [x]: 'x' } }), A.vars({ primes: count }));
  }
  A.step(`${count} primes below ${n}.`, A.text('Result', count, 'ok'));
}
A.scenario('Below 10', 'n = 10', () => run(10));
""",
        ),
        dict(
            name='Sieve of Eratosthenes',
            idea='Cross out multiples of each prime, starting at its square; whatever survives is prime.',
            approach=r"""
**Sieve.** Walk `i` upward. If `i` is not crossed out, it is prime: count it and cross out `i·i, i·i + i, …` (smaller multiples were
crossed out by smaller primes already). Use `long long` for `i·i` so large `i` does not overflow.

* Time: **O(n log log n)** — the classic sieve bound.
* Space: **O(n)** — one flag per number.
""",
            code=r"""
class CountPrimes {
public:
    int countPrimes(int n) {
        std::vector<bool> composite(std::max(n, 2));
        int count = 0;
        for (int i = 2; i < n; ++i) {
            if (composite[i]) continue;
            ++count;
            for (long long j = static_cast<long long>(i) * i; j < n; j += i) composite[static_cast<int>(j)] = true;
        }
        return count;
    }
};
""",
            trace=r"""
function run(n) {
  const nums = Array.from({ length: n }, (_, i) => i), comp = new Array(n).fill(false), hl = { 0: 'dim', 1: 'dim' };
  A.step(`Find the primes below ${n}. 0 and 1 are not prime.`, A.arr('numbers', nums, { hl }));
  let count = 0, said = false;
  for (let i = 2; i < n; i++) {
    if (comp[i]) continue;
    count++; hl[i] = 'ok';
    const crossed = [];
    for (let j = i * i; j < n; j += i) if (!comp[j]) { comp[j] = true; crossed.push(j); hl[j] = 'bad'; }
    if (crossed.length) A.step(`${i} survived, so it is prime. Cross out its multiples from ${i}² = ${i * i}: ${crossed.join(', ')}.`, A.arr('numbers', nums, { hl, ptr: { [i]: 'p' } }), A.vars({ primes: count }));
    else if (i * i >= n && !said) { said = true; A.step(`${i}² ≥ ${n}: no more crossing out is needed. Every number still standing is prime.`, A.arr('numbers', nums, { hl, ptr: { [i]: 'p' } }), A.vars({ primes: count })); }
  }
  A.step(`${count} primes below ${n}.`, A.arr('numbers', nums, { hl }), A.text('Result', count, 'ok'));
}
A.scenario('Below 30', 'n = 30', () => run(30));
A.scenario('Below 10', 'n = 10', () => run(10));
""",
        ),
    ],
)
