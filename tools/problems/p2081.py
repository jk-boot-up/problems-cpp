"""2081. Sum of k-Mirror Numbers"""

PROBLEM = dict(
    num=2081,
    slug='sum-of-k-mirror-numbers',
    title='Sum of k-Mirror Numbers',
    diff='Hard',
    topic='Enumeration',
    spec=r"""
A `k`-mirror number is a palindrome both in base 10 and in base `k`. Return the sum of the `n` smallest ones.

**Example**
```
k = 2, n = 5  → 25   (1, 3, 5, 7, 9)
k = 3, n = 7  → 499  (1, 2, 4, 8, 121, 151, 212)
```

**Constraints**
* `2 <= k <= 9`, `1 <= n <= 30`
""",
    test=r"""
static MirrorNumbers solution;

TEST(examples) {
    expectEqual(25LL, solution.kMirror(2, 5));
    expectEqual(499LL, solution.kMirror(3, 7));
    expectEqual(20379000LL, solution.kMirror(7, 17));
    expectEqual(227LL, solution.kMirror(9, 9));
}
""",
    versions=[
        dict(
            name='Test every number',
            idea='Count up and test both bases.',
            approach=r"""
**Brute force.** Testing base `k` first is just as good. For the largest inputs, the numbers reach billions.

* Time: **O(V log V)** — all numbers up to the largest one found.
* Space: **O(1)**
""",
            code=r"""
class MirrorNumbers {
public:
    long long kMirror(int k, int n) {
        long long sum = 0;
        for (long long number = 1; n > 0; ++number) {
            if (!isMirror(number, 10) || !isMirror(number, k)) continue;
            sum += number;
            --n;
        }
        return sum;
    }

private:
    bool isMirror(long long number, int base) {
        long long reversed = 0;
        for (long long rest = number; rest > 0; rest /= base) reversed = base * reversed + rest % base;
        return reversed == number;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(k, n) {
  const F = []; let s = 0; const P = t => t === [...t].reverse().join(''); A.step('Count up from 1.', A.vars({ k, n })); for (let x = 1; F.length < n; x++) { const b = x.toString(k), p = P(String(x)), q = P(b); if (p && q) { F.push(x); s += x; } A.step(`${x} and ${b}: ${p && q ? 'both are palindromes' : p ? `only in base 10` : q ? `only in base ${k}` : 'neither'}.`, A.arr('found', F, { noIdx: true, hl: p && q ? { [F.length - 1]: 'ok' } : {} }), A.vars({ sum: s })); } A.step(`Sum ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Base 2', 'n = 5', () => run(2, 5));
""",
        ),
        dict(
            name='Generate decimal palindromes',
            idea='Build only numbers that are palindromes in base 10 and test them in base k.',
            approach=r"""
**Mirror a half.** For each length, take all first halves in rising order and append their mirror image, without the middle digit if the length is odd. This gives all decimal palindromes in rising order. Test each by reversing it in base `k`.

* Time: **O(√V · log V)** — `V` is the largest number found; there are about `2√V` palindromes up to it.
* Space: **O(1)**
""",
            code=r"""
class MirrorNumbers {
public:
    long long kMirror(int k, int n) {
        long long sum = 0;
        for (long long from = 1;; from *= 10) {
            for (int odd = 1; odd >= 0; --odd) {
                for (long long half = from; half < 10 * from; ++half) {
                    long long number = half;
                    for (long long rest = odd == 1 ? half / 10 : half; rest > 0; rest /= 10)
                        number = 10 * number + rest % 10;
                    if (!isMirror(number, k)) continue;
                    sum += number;
                    if (--n == 0) return sum;
                }
            }
        }
    }

private:
    bool isMirror(long long number, int base) {
        long long reversed = 0;
        for (long long rest = number; rest > 0; rest /= base) reversed = base * reversed + rest % base;
        return reversed == number;
    }
};
""",
            trace=r"""
function run(k, n) {
  const F = []; let s = 0; A.step(`Decimal palindromes, tested in base ${k}.`, A.vars({ k, n })); for (let L = 1; ; L++) { const h = Math.ceil(L / 2), a = 10 ** (h - 1); for (let q = a; q < 10 * a; q++) { const t = String(q), x = +(t + [...t].reverse().slice(L % 2).join('')), b = x.toString(k), o = b === [...b].reverse().join(''); if (o) { F.push(x); s += x; } if (o || L < 3) A.step(`${x} is ${b} in base ${k}: ${o ? 'a mirror number' : 'not a palindrome'}.`, A.chars('base 10', String(x)), A.chars(`base ${k}`, b, { hl: Object.fromEntries([...b].map((_, i) => [i, o ? 'ok' : 'bad'])) }), A.arr('found', F, { noIdx: true }), A.vars({ sum: s })); if (F.length === n) { A.step(`Sum ${s}.`, A.text('Result', s, 'ok')); return; } } } }
A.scenario('Base 2', 'n = 5', () => run(2, 5));
A.scenario('Base 3', 'n = 7', () => run(3, 7));
""",
        ),
    ],
)
