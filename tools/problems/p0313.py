"""313. Super Ugly Number"""

PROBLEM = dict(
    num=313,
    slug='super-ugly-number',
    title='Super Ugly Number',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
A **super ugly number** is a positive integer whose prime factors all appear in the array `primes`. Return the `n`-th super ugly number
(1 is the first). The answer fits in a 32-bit signed integer.

**Example**
```
n = 12, primes = [2,7,13,19] → 32
   (1,2,4,7,8,13,14,16,19,26,28,32)
n = 1,  primes = [2,3,5]     → 1
```

**Constraints**
* `1 <= n <= 10^5`, `1 <= primes.length <= 100`, primes are distinct and sorted
""",
    test=r"""
static SuperUglyNumber solution;

TEST(examples) {
    expectEqual(32, solution.nthSuperUglyNumber(12, {2, 7, 13, 19}));
    expectEqual(1, solution.nthSuperUglyNumber(1, {2, 3, 5}));
    expectEqual(12, solution.nthSuperUglyNumber(10, {2, 3, 5}));
    expectEqual(1024, solution.nthSuperUglyNumber(11, {2}));
}
""",
    versions=[
        dict(
            name='Heap of candidates',
            idea='Take the smallest number and add its products with all primes.',
            approach=r"""
**Priority queue.** Every super ugly number is a smaller one times a prime. The same product can be created in several ways, so equal numbers are removed together. Most of the products are never needed. They can exceed 32 bits, so use `long long`.

* Time: **O(n · k · log(n · k))** — `k` products per number, each with a heap operation.
* Space: **O(n · k)** — the heap.
""",
            code=r"""
class SuperUglyNumber {
public:
    int nthSuperUglyNumber(int n, const std::vector<int>& primes) {
        std::priority_queue<long long, std::vector<long long>, std::greater<>> heap;
        heap.push(1);
        while (true) {
            long long smallest = heap.top();
            while (!heap.empty() && heap.top() == smallest) heap.pop();
            if (--n == 0) return static_cast<int>(smallest);
            for (int prime : primes) heap.push(smallest * prime);
        }
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(n, P) {
  let H = [1]; const O = []; A.step('Begin with 1.', A.arr('primes', P), A.arr('heap, sorted', H, { noIdx: true })); while (O.length < n) { H.sort((a, b) => a - b); const x = H[0], d = H.filter(y => y === x).length; H = H.filter(y => y !== x); O.push(x); if (O.length === n) { A.step(`${x} is number ${n}.`, A.arr('numbers', O, { noIdx: true, hl: { [n - 1]: 'ok' } }), A.text('Result', x, 'ok')); return; } P.forEach(p => H.push(x * p)); H.sort((a, b) => a - b); A.step(`Take ${x}${d > 1 ? ` (${d} times in the heap)` : ''} and add ${P.map(p => x * p).join(', ')}.`, A.arr('numbers', O, { noIdx: true, hl: { [O.length - 1]: 'ok' } }), A.arr('heap, sorted', H.slice(0, 12), { noIdx: true })); }
}
A.scenario('Four primes', 'n = 8, primes 2, 7, 13, 19', () => run(8, [2, 7, 13, 19]));
A.scenario('Repeated products', 'n = 7, primes 2, 3, 5', () => run(7, [2, 3, 5]));
""",
        ),
        dict(
            name='One pointer per prime',
            idea='The three-pointer merge from Ugly Number II, with one pointer per prime.',
            approach=r"""
**k-way merge.** Every super ugly number is a smaller one times some prime. Keep a pointer `idx[j]` per prime: the smallest number not
yet multiplied by `primes[j]`. The next number is the smallest candidate `ugly[idx[j]] * primes[j]`; advance every pointer that produced
it to skip duplicates. Candidates can exceed 32 bits, so use `long long`.

* Time: **O(n · k)** — `k` candidates per number.
* Space: **O(n + k)** — the sequence and pointers.
""",
            code=r"""
class SuperUglyNumber {
public:
    int nthSuperUglyNumber(int n, const std::vector<int>& primes) {
        std::vector<long long> ugly(n);
        ugly[0] = 1;
        std::vector<int> idx(primes.size());
        for (int i = 1; i < n; ++i) {
            long long next = LLONG_MAX;
            for (int j = 0; j < std::ssize(primes); ++j) next = std::min(next, ugly[idx[j]] * primes[j]);
            ugly[i] = next;
            for (int j = 0; j < std::ssize(primes); ++j)
                if (ugly[idx[j]] * primes[j] == next) ++idx[j];
        }
        return static_cast<int>(ugly[n - 1]);
    }
};
""",
            trace=r"""
function run(n, primes) {
  const u = [1], idx = primes.map(() => 0);
  A.step(`Primes [${primes}]. Each prime has a pointer to the smallest number it has not multiplied yet.`, A.arr('ugly', u), A.arr('pointer per prime', idx));
  for (let i = 1; i < n; i++) {
    const cand = primes.map((p, j) => u[idx[j]] * p), next = Math.min(...cand);
    u.push(next);
    const moved = primes.filter((p, j) => cand[j] === next);
    primes.forEach((p, j) => { if (cand[j] === next) idx[j]++; });
    A.step(`Candidates ${cand.join(', ')}. Take ${next}; advance the pointer of ${moved.join(' and ')}.`, A.arr('ugly', u, { hl: { [i]: 'ok' } }), A.arr('candidates', cand, { hl: Object.fromEntries(cand.map((c, j) => [j, c === next ? 'ok' : ''])) }));
  }
  A.step(`The ${n}th super ugly number is ${u[n - 1]}.`, A.text('Result', u[n - 1], 'ok'));
}
A.scenario('Example', 'n = 12, primes = [2,7,13,19]', () => run(12, [2, 7, 13, 19]));
""",
        ),
    ],
)
