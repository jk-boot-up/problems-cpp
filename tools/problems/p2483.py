"""2483. Minimum Penalty for a Shop"""

PROBLEM = dict(
    num=2483,
    slug='minimum-penalty-for-a-shop',
    title='Minimum Penalty for a Shop',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
`customers[i]` is `Y` if customers come in hour `i`, otherwise `N`. If the shop closes at hour `j`, each open hour without customers and each closed hour with customers costs 1. Return the earliest hour with the lowest penalty.

**Example**
```
"YYNY"  → 2
"NNNNN" → 0
"YYYY"  → 4
```

**Constraints**
* `1 <= customers.length <= 10^5`
""",
    test=r"""
static BestClosingTime solution;

TEST(examples) {
    expectEqual(2, solution.bestClosingTime("YYNY"));
    expectEqual(0, solution.bestClosingTime("NNNNN"));
    expectEqual(4, solution.bestClosingTime("YYYY"));
    expectEqual(5, solution.bestClosingTime("NYNYYN"));
}
""",
    versions=[
        dict(
            name='Penalty for every hour',
            idea='Count the wrong hours for each closing time.',
            approach=r"""
**Definition.** For closing hour `j`, count the `N` before `j` and the `Y` from `j` on.

* Time: **O(n²)** — a pass for each of the `n + 1` hours.
* Space: **O(1)**
""",
            code=r"""
class BestClosingTime {
public:
    int bestClosingTime(const std::string& customers) {
        int n = std::ssize(customers), best = n + 1, hour = 0;
        for (int j = 0; j <= n; ++j) {
            int penalty = 0;
            for (int i = 0; i < n; ++i)
                if (customers[i] == (i < j ? 'N' : 'Y')) ++penalty;
            if (penalty < best) {
                best = penalty;
                hour = j;
            }
        }
        return hour;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s) {
  let b = Infinity, h = 0; A.step('Try every closing hour.', A.chars('customers', s)); for (let j = 0; j <= s.length; j++) { const H = {}; let p = 0; [...s].forEach((c, i) => { const w = c === (i < j ? 'N' : 'Y'); if (w) p++; H[i] = w ? 'bad' : 'ok'; }); if (p < b) { b = p; h = j; } A.step(`Close at ${j}: ${p} wrong hour${p === 1 ? '' : 's'}.`, A.chars('customers', s, { hl: H }), A.chars('open or closed', [...s].map((_, i) => (i < j ? 'o' : 'c'))), A.vars({ best: b, hour: h })); } A.step(`Close at hour ${h}.`, A.text('Result', h, 'ok'));
}
A.scenario('A tie', '"YYNY"', () => run('YYNY'));
""",
        ),
        dict(
            name='Running score',
            idea='Moving the closing time past an hour with customers lowers the penalty by 1, past an empty one raises it.',
            approach=r"""
**Only differences matter.** The penalty for closing at hour 0 is unknown but not needed. Staying open for one more `Y` improves it by 1, one more `N` worsens it by 1. So look for the first prefix with the largest score `#Y - #N`.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class BestClosingTime {
public:
    int bestClosingTime(const std::string& customers) {
        int score = 0, best = 0, hour = 0;
        for (int i = 0; i < std::ssize(customers); ++i) {
            score += customers[i] == 'Y' ? 1 : -1;
            if (score > best) {
                best = score;
                hour = i + 1;
            }
        }
        return hour;
    }
};
""",
            trace=r"""
function run(s) {
  let c = 0, b = 0, h = 0; const S = [0]; A.step('Closing at hour 0 has the score 0.', A.chars('customers', s), A.arr('score by closing hour', S)); [...s].forEach((x, i) => { c += x === 'Y' ? 1 : -1; S.push(c); const w = c > b; if (w) { b = c; h = i + 1; } A.step(`Hour ${i} is ${x}: score ${c}${w ? `, close at ${h}` : ''}.`, A.chars('customers', s, { hl: { [i]: x === 'Y' ? 'ok' : 'bad' } }), A.arr('score by closing hour', S, { hl: { [h]: 'ok' } }), A.vars({ best: b, hour: h })); }); A.step(`Close at hour ${h}.`, A.text('Result', h, 'ok'));
}
A.scenario('A tie', '"YYNY"', () => run('YYNY'));
A.scenario('Empty hours first', '"NYNYYN"', () => run('NYNYYN'));
""",
        ),
    ],
)
