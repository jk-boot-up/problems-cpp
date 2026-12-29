"""1137. N-th Tribonacci Number"""

PROBLEM = dict(
    num=1137,
    slug='n-th-tribonacci-number',
    title='N-th Tribonacci Number',
    diff='Easy',
    topic='1D DP',
    spec=r"""
`T0 = 0`, `T1 = 1`, `T2 = 1`, and `T(n+3) = T(n) + T(n+1) + T(n+2)`. Return `Tn`.

**Example**
```
n = 4 → 4,   n = 25 → 1389537
```

**Constraints**
* `0 <= n <= 37`
""",
    test=r"""
static Tribonacci solution;

static void values(int n, int expected) { expectEqual(expected, solution.tribonacci(n)); }

TEST(valuesTable) {
    values(0, 0);
    values(1, 1);
    values(2, 1);
    values(4, 4);
    values(25, 1389537);
    values(37, 2082876103);
}
""",
    versions=[
        dict(
            name='Memoized recursion',
            idea='Follow the definition and store each value.',
            approach=r"""
**Top-down.** Without the memory, the number of calls would grow exponentially. With it, each value is computed once.

* Time: **O(n)** — one computation per index.
* Space: **O(n)** — memory and recursion depth.
""",
            code=r"""
class Tribonacci {
public:
    int tribonacci(int n) {
        std::vector<int> memo(n + 1);
        return value(n, memo);
    }

private:
    int value(int n, std::vector<int>& memo) {
        if (n < 2) return n;
        if (n == 2) return 1;
        if (memo[n] == 0) memo[n] = value(n - 1, memo) + value(n - 2, memo) + value(n - 3, memo);
        return memo[n];
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(n) {
  const M = Array(n + 1).fill(''), S = []; const V = i => [A.arr('memory', M, { hl: i === undefined ? {} : { [i]: 'cur' } }), A.stack('open calls', S)]; A.step(`Ask for T(${n}).`, V()); const f = i => { if (i <= 2) return i ? 1 : 0; if (M[i] !== '') { A.step(`T(${i}) = ${M[i]} is already stored.`, V(i)); return M[i]; } S.push(`T(${i})`); A.step(`T(${i}) needs T(${i - 1}), T(${i - 2}) and T(${i - 3}).`, V(i)); const v = f(i - 1) + f(i - 2) + f(i - 3); M[i] = v; A.step(`T(${i}) = ${v}: store it.`, V(i)); S.pop(); return v; }, r = f(n); A.step(`${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Seventh value', 'n = 7', () => run(7));
A.scenario('Fourth value', 'n = 4', () => run(4));
""",
        ),
        dict(
            name='Three rolling values',
            idea='Each term is the sum of the previous three; keep only three rolling values.',
            approach=r"""
**Rolling window.** Shift `(a, b, c)` forward `n - 2` times.

* Time: **O(n)** — one loop.
* Space: **O(1)** — three ints.
""",
            code=r"""
class Tribonacci {
public:
    int tribonacci(int n) {
        if (n == 0) return 0;
        int a = 0, b = 1, c = 1;
        for (int i = 3; i <= n; ++i) {
            int d = a + b + c;
            a = b;
            b = c;
            c = d;
        }
        return c;
    }
};
""",
            trace=r"""
function run(n) {
  const t = [0, 1, 1];
  A.step('T0 = 0, T1 = 1, T2 = 1.', A.arr('T', t));
  for (let i = 3; i <= n; i++) { t.push(t[i - 1] + t[i - 2] + t[i - 3]); A.step(`T${i} = ${t[i - 3]} + ${t[i - 2]} + ${t[i - 1]} = ${t[i]}.`, A.arr('T', t, { hl: { [i]: 'ok', [i - 1]: 'sel', [i - 2]: 'sel', [i - 3]: 'sel' } })); }
  A.step(`T${n} = ${t[n]}. Only the last three values are ever needed.`, A.text('Result', t[n], 'ok'));
}
A.scenario('n = 7', 'T7', () => run(7));
""",
        ),
    ],
)
