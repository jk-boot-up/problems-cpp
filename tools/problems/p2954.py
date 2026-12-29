"""2954. Count the Number of Infection Sequences"""

PROBLEM = dict(
    num=2954,
    slug='count-the-number-of-infection-sequences',
    title='Count the Number of Infection Sequences',
    diff='Hard',
    topic='Math',
    spec=r"""
`n` people stand in a line; those at the sorted positions `sick` are infected. In each step, one healthy person next to an infected one is infected. Return the number of different orders, modulo `10^9 + 7`.

**Example**
```
n = 5, sick = [0,4] → 4
n = 4, sick = [1]   → 3
```

**Constraints**
* `2 <= n <= 10^5`
""",
    test=r"""
static InfectionSequences solution;

TEST(examples) {
    expectEqual(4, solution.numberOfSequence(5, {0, 4}));
    expectEqual(3, solution.numberOfSequence(4, {1}));
    expectEqual(1, solution.numberOfSequence(3, {0}));
    expectEqual(60, solution.numberOfSequence(7, {1, 4}));
}
""",
    versions=[
        dict(
            name="Binomials with Pascal's triangle",
            idea='Merge the gaps one after the other; each merge is a binomial coefficient.',
            approach=r"""
**No modular division.** Going through the gaps, the places for a gap of length `g` among all `t` steps so far, itself included, can be chosen in `C(t, g)` ways. Each row of Pascal's triangle needs only additions. Gaps are processed in order, so the row number `t` only grows.

* Time: **O(n²)** — up to `n` rows of the triangle.
* Space: **O(n)** — one row.
""",
            code=r"""
class InfectionSequences {
public:
    int numberOfSequence(int n, const std::vector<int>& sick) {
        int mod = 1'000'000'007, row = 0;
        std::vector<long long> choose(n + 1);
        choose[0] = 1;
        long long ways = 1;
        for (int i = 0; i <= std::ssize(sick); ++i) {
            int from = i == 0 ? 0 : sick[i - 1] + 1, to = i == std::ssize(sick) ? n : sick[i], gap = to - from;
            for (int target = row + gap; row < target; ++row)
                for (int j = row + 1; j > 0; --j) choose[j] = (choose[j] + choose[j - 1]) % mod;
            ways = ways * choose[gap] % mod;
            if (i > 0 && i < std::ssize(sick))
                for (int k = 1; k < gap; ++k) ways = ways * 2 % mod;
        }
        return static_cast<int>(ways);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n, s) {
  const C = (a, b) => { let r = 1; for (let i = 1; i <= b; i++) r = r * (a - b + i) / i; return Math.round(r); }, L = [...Array(n).keys()].map(i => (s.includes(i) ? '✕' : '')); let t = 0, w = 1; A.step('Merge the gaps one by one.', A.arr('line', L), A.vars({ ways: 1 })); for (let i = 0; i <= s.length; i++) { const a = i ? s[i - 1] + 1 : 0, b = i === s.length ? n : s[i], g = b - a; if (!g) { A.step('An empty gap: nothing changes.', A.arr('line', L)); continue; } t += g; const c = C(t, g); w *= c; A.step(`Gap of ${g}: choose its places among ${t} steps, C(${t}, ${g}) = ${c}.`, A.arr('line', L, { range: [a, b - 1] }), A.vars({ steps: t, ways: w })); if (i && i < s.length && g > 1) { w *= 2 ** (g - 1); A.step(`It can be filled from both ends: times 2^${g - 1}.`, A.arr('line', L, { range: [a, b - 1] }), A.vars({ steps: t, ways: w })); } } A.step(`${w} sequences.`, A.text('Result', w, 'ok'));
}
A.scenario('Three gaps', 'n = 7, sick = [1,4]', () => run(7, [1, 4]));
""",
        ),
        dict(
            name='Mix the gaps, double the inner ones',
            idea='Interleave the gaps with a multinomial coefficient; an inner gap can be filled from both ends.',
            approach=r"""
**Gaps are independent.** A gap at the border can be filled in only one order. A gap of length `g` between two infected people offers a choice of end each time except the last: `2^(g - 1)` orders. The steps of different gaps can be mixed freely: `healthy! / (g1! · g2! · …)`. Divide by using modular inverses of the factorials.

* Time: **O(n)** — factorials and one pass over the gaps.
* Space: **O(n)** — factorial tables.
""",
            code=r"""
class InfectionSequences {
    static constexpr long long MOD = 1'000'000'007;

public:
    int numberOfSequence(int n, const std::vector<int>& sick) {
        std::vector<long long> factorial(n + 1);
        std::vector<long long> inverse(n + 1);
        factorial[0] = 1;
        for (int i = 1; i <= n; ++i) factorial[i] = factorial[i - 1] * i % MOD;
        inverse[n] = power(factorial[n], MOD - 2);
        for (int i = n; i > 0; --i) inverse[i - 1] = inverse[i] * i % MOD;
        long long ways = factorial[n - std::ssize(sick)];
        ways = ways * inverse[sick[0]] % MOD * inverse[n - 1 - sick.back()] % MOD;
        for (int i = 1; i < std::ssize(sick); ++i) {
            int gap = sick[i] - sick[i - 1] - 1;
            if (gap > 0) ways = ways * inverse[gap] % MOD * power(2, gap - 1) % MOD;
        }
        return static_cast<int>(ways);
    }

private:
    long long power(long long base, long long exponent) {
        long long result = 1;
        for (base %= MOD; exponent > 0; exponent >>= 1, base = base * base % MOD)
            if ((exponent & 1) == 1) result = result * base % MOD;
        return result;
    }
};
""",
            trace=r"""
function run(n, s) {
  const F = k => (k < 2 ? 1 : k * F(k - 1)), L = [...Array(n).keys()].map(i => (s.includes(i) ? '✕' : '')); A.step('✕ marks the infected people.', A.arr('line', L)); const h = n - s.length; let w = F(h); A.step(`${h} healthy people: ${h}! = ${w} orders without any rules.`, A.arr('line', L), A.vars({ ways: w })); const g = [[0, s[0] - 1, true], ...s.slice(1).map((x, i) => [s[i] + 1, x - 1, false]), [s.at(-1) + 1, n - 1, true]].filter(x => x[1] >= x[0]); g.forEach(([a, b, e]) => { const k = b - a + 1; w = w / F(k) * (e ? 1 : 2 ** (k - 1)); A.step(e ? `Gap of ${k} at the border: only one order. Divide by ${k}!.` : `Gap of ${k} between two infected people: divide by ${k}!, times 2^${k - 1} orders.`, A.arr('line', L, { range: [a, b] }), A.vars({ ways: w })); }); A.step(`${w} sequences.`, A.text('Result', w, 'ok'));
}
A.scenario('Gap between two', 'n = 5, sick = [0,4]', () => run(5, [0, 4]));
A.scenario('Three gaps', 'n = 7, sick = [1,4]', () => run(7, [1, 4]));
""",
        ),
    ],
)
