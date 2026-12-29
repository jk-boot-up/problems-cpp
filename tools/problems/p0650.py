"""650. 2 Keys Keyboard"""

PROBLEM = dict(
    num=650,
    slug='2-keys-keyboard',
    title='2 Keys Keyboard',
    diff='Medium',
    topic='Math',
    spec=r"""
The screen starts with one `'A'`. Each step is either **Copy All** (copy everything on screen) or **Paste** (append the last copy). Return
the minimum number of steps to get exactly `n` letters.

**Example**
```
n = 3 → 3   (copy, paste, paste)
n = 1 → 0
n = 6 → 5   (copy, paste → 2; copy, paste, paste → 6)
```

**Constraints**
* `1 <= n <= 1000`
""",
    test=r"""
static TwoKeysKeyboard solution;

static void steps(int n, int expected) { expectEqual(expected, solution.minSteps(n)); }

TEST(stepsTable) {
    steps(1, 0);
    steps(2, 2);
    steps(3, 3);
    steps(4, 4);
    steps(6, 5);
    steps(9, 6);
    steps(997, 997);
    steps(1000, 21);
}
""",
    versions=[
        dict(
            name='Dynamic programming over divisors',
            idea='best[i] = min over divisors d of i of best[d] + i / d: reach d, then copy and paste up to i.',
            approach=r"""
**DP.** To reach `i` the last copy happened at some length `d` dividing `i`; then one copy and `i/d - 1` pastes follow. So
`best[i] = min(best[d] + i / d)` over divisors `d < i`, with `best[1] = 0`.

* Time: **O(n²)** — trying every smaller length for each `i`.
* Space: **O(n)** — the table.
""",
            code=r"""
class TwoKeysKeyboard {
public:
    int minSteps(int n) {
        std::vector<int> best(n + 1);
        for (int i = 2; i <= n; ++i) {
            best[i] = i;
            for (int d = 2; d < i; ++d)
                if (i % d == 0) best[i] = std::min(best[i], best[d] + i / d);
        }
        return best[n];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n) {
  const best = new Array(n + 1).fill(0);
  A.step('best[1] = 0: one A is already there.', A.arr('best', best));
  for (let i = 2; i <= n; i++) {
    best[i] = i; let from = 1;
    for (let d = 2; d < i; d++) if (i % d === 0 && best[d] + i / d < best[i]) { best[i] = best[d] + i / d; from = d; }
    A.step(`best[${i}] = ${best[i]}: reach ${from}, then copy and paste ${i / from - 1} time${i / from - 1 === 1 ? '' : 's'}.`, A.arr('best', best, { hl: { [i]: 'ok', [from]: 'cur' } }));
  }
  A.step(`Answer: ${best[n]}.`, A.text('Result', best[n], 'ok'));
}
A.scenario('n = 12', 'n = 12', () => run(12));
""",
        ),
        dict(
            name='Sum of prime factors',
            idea='Copying d letters and pasting them d − 1 more times multiplies the count by d at a cost of d, so the answer is the sum of the prime factors.',
            approach=r"""
**Factorisation.** A copy followed by `d - 1` pastes multiplies the length by `d` and costs `d` steps. So any plan is a factorisation
`n = d₁ · d₂ · …` with cost `d₁ + d₂ + …`. Splitting a composite `d = a · b` never costs more (`a + b <= a · b`), so the minimum is the
sum of the prime factors (with multiplicity).

* Time: **O(√n)** — trial division.
* Space: **O(1)**.
""",
            code=r"""
class TwoKeysKeyboard {
public:
    int minSteps(int n) {
        int steps = 0;
        for (int d = 2; d * d <= n; ++d)
            while (n % d == 0) {
                steps += d;
                n /= d;
            }
        if (n > 1) steps += n;
        return steps;
    }
};
""",
            trace=r"""
function run(n) {
  A.step(`Copy once, paste d − 1 times: the count is multiplied by d for d steps. So split ${n} into prime factors.`, A.vars({ n }));
  let m = n, steps = 0; const f = [];
  for (let d = 2; d * d <= m; d++) while (m % d === 0) { f.push(d); steps += d; m /= d; A.step(`${d} divides it: copy + ${d - 1} paste${d > 2 ? 's' : ''} (${d} steps). ${m} left to build up.`, A.arr('factors', f, { hl: { [f.length - 1]: 'cur' } }), A.vars({ steps, left: m })); }
  if (m > 1) { f.push(m); steps += m; A.step(`${m} is prime: copy + ${m - 1} pastes (${m} steps).`, A.arr('factors', f, { hl: { [f.length - 1]: 'cur' } }), A.vars({ steps })); }
  A.step(`${f.length ? f.join(' + ') : '0'} = ${steps} steps.`, A.text('Result', steps, 'ok'));
}
A.scenario('n = 12', 'n = 12', () => run(12));
A.scenario('n = 9', 'n = 9', () => run(9));
""",
        ),
    ],
)
