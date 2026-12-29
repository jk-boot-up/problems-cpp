"""420. Strong Password Checker"""

PROBLEM = dict(
    num=420,
    slug='strong-password-checker',
    title='Strong Password Checker',
    diff='Hard',
    topic='Greedy',
    spec=r"""
A strong password has 6 to 20 characters, at least one lower-case letter, one upper-case letter and one digit, and no three equal characters in a row. One step inserts, deletes or replaces a character. Return the fewest steps that make `password` strong.

**Example**
```
"a"        → 5
"aA1"      → 3
"1337C0d3" → 0
```

**Constraints**
* `1 <= password.length <= 50`
""",
    test=r"""
static StrongPassword solution;

TEST(examples) {
    expectEqual(5, solution.strongPasswordChecker("a"));
    expectEqual(3, solution.strongPasswordChecker("aA1"));
    expectEqual(0, solution.strongPasswordChecker("1337C0d3"));
    expectEqual(2, solution.strongPasswordChecker("aaa111"));
    expectEqual(8, solution.strongPasswordChecker("bbaaaaaaaaaaaaaaacccccc"));
}
""",
    versions=[
        dict(
            name='Delete one by one from a heap',
            idea='Give each forced deletion to the run where it brings the next saving soonest.',
            approach=r"""
**Priority queue.** The runs are ordered by `length % 3`: at remainder 0, a single deletion saves a replacement. Each forced deletion shortens the best run by one and puts it back. Afterwards the remaining runs need `length / 3` replacements each.

* Time: **O(n log n)** — up to `n` deletions, each a heap operation.
* Space: **O(n)** — the runs.
""",
            code=r"""
class StrongPassword {
public:
    int strongPasswordChecker(const std::string& password) {
        int n = std::ssize(password), kinds = 0, replacements = 0;
        // the run whose length mod 3 is smallest comes first
        auto later = [](int a, int b) { return a % 3 != b % 3 ? a % 3 > b % 3 : a > b; };
        std::priority_queue<int, std::vector<int>, decltype(later)> runs(later);
        for (int i = 0, j; i < n; i = j) {
            char c = password[i];
            kinds |= std::islower(c) ? 1 : std::isupper(c) ? 2 : std::isdigit(c) ? 4 : 0;
            for (j = i; j < n && password[j] == c;) ++j;
            if (j - i >= 3) runs.push(j - i);
        }
        int missing = 3 - std::popcount(static_cast<unsigned>(kinds));
        if (n < 6) return std::max(6 - n, missing);
        int remove = std::max(0, n - 20);
        for (int k = 0; k < remove && !runs.empty(); ++k) {
            int length = runs.top() - 1;
            runs.pop();
            if (length >= 3) runs.push(length);
        }
        for (; !runs.empty(); runs.pop()) replacements += runs.top() / 3;
        return remove + std::max(replacements, missing);
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(p) {
  const n = p.length, m = [/[a-z]/, /[A-Z]/, /[0-9]/].filter(x => !x.test(p)).length; let R = []; for (let i = 0, j; i < n; i = j) { for (j = i; j < n && p[j] === p[i];) j++; if (j - i > 2) R.push(j - i); } const O = () => R.sort((a, b) => a % 3 - b % 3 || a - b), d = n - 20; O(); A.step(`${n} characters: ${d} deletions are forced.`, A.chars('password', p), A.arr('runs, best first', R, { noIdx: true })); for (let k = 1; k <= d && R.length; k++) { const L = R.shift(); if (L > 3) R.push(L - 1); O(); A.step(`Deletion ${k}: shorten the run of ${L} to ${L - 1}${L % 3 === 0 ? ', which saves a replacement' : ''}.`, A.arr('runs, best first', R, { noIdx: true })); } const r = R.reduce((a, L) => a + Math.floor(L / 3), 0); A.step(`The runs left need ${r} replacements; ${m} kind${m === 1 ? ' is' : 's are'} missing.`, A.arr('runs', R, { noIdx: true }), A.vars({ replacements: r, missing: m })); A.step(`${d} + max(${r}, ${m}) = ${d + Math.max(r, m)}.`, A.text('Result', d + Math.max(r, m), 'ok'));
}
A.scenario('Too long', '23 characters', () => run('bbaaaaaaaaaaaaaaacccccc'));
""",
        ),
        dict(
            name='Combine the three rules',
            idea='Replacements break runs and add missing kinds at once; use forced deletions where they save the most replacements.',
            approach=r"""
**Three cases.** *Too short:* the answer is `max(6 - n, missing kinds)`; insertions also break runs. *Right length:* a run of length `L` needs `L / 3` replacements, which can supply missing kinds: `max(replacements, missing)`. *Too long:* `n - 20` deletions are forced. Deleting 1 from a run with `L % 3 == 0`, 2 from one with `L % 3 == 1`, and 3 from any other saves one replacement, so use the deletions in this order.

* Time: **O(n)** — one pass and a few loops over the runs.
* Space: **O(n)** — the runs.
""",
            code=r"""
class StrongPassword {
public:
    int strongPasswordChecker(const std::string& password) {
        int n = std::ssize(password), lower = 1, upper = 1, digit = 1, replacements = 0;
        std::vector<int> runs(3);  // number of long runs by length % 3
        for (int i = 0, j; i < n; i = j) {
            char c = password[i];
            if (std::islower(c)) lower = 0;
            else if (std::isupper(c)) upper = 0;
            else if (std::isdigit(c)) digit = 0;
            for (j = i; j < n && password[j] == c;) ++j;
            if (j - i < 3) continue;
            replacements += (j - i) / 3;
            ++runs[(j - i) % 3];
        }
        int missing = lower + upper + digit;
        if (n < 6) return std::max(6 - n, missing);
        if (n <= 20) return std::max(replacements, missing);
        int delete_ = n - 20, left = delete_;
        for (int cost = 1; cost <= 2; ++cost) {
            int saved = std::min(runs[cost - 1], left / cost);
            replacements -= saved;
            left -= saved * cost;
        }
        replacements = std::max(0, replacements - left / 3);
        return delete_ + std::max(replacements, missing);
    }
};
""",
            trace=r"""
function run(p) {
  const n = p.length, m = [[/[a-z]/, 'lower-case letter'], [/[A-Z]/, 'upper-case letter'], [/[0-9]/, 'digit']].filter(x => !x[0].test(p)).map(x => x[1]); A.step(`${n} characters: ${n < 6 ? 'too short' : n > 20 ? 'too long' : 'the length is fine'}.`, A.chars('password', p)); A.step(m.length ? `Missing: ${m.join(', ')}.` : 'All three kinds are there.', A.chars('password', p), A.vars({ missing: m.length })); const R = [], hl = {}; for (let i = 0, j; i < n; i = j) { for (j = i; j < n && p[j] === p[i];) j++; if (j - i > 2) { R.push(j - i); for (let k = i; k < j; k++) hl[k] = 'bad'; } } let r = R.reduce((a, L) => a + Math.floor(L / 3), 0); A.step(R.length ? `Runs of three or more: lengths ${R.join(', ')}. They need ${r} replacement${r > 1 ? 's' : ''}.` : 'No run of three equal characters.', A.chars('password', p, { hl })); let ans; if (n < 6) { ans = Math.max(6 - n, m.length); A.step(`Insertions fix everything: max(${6 - n}, ${m.length}) = ${ans}.`, A.vars({ 'too short by': 6 - n, missing: m.length })); } else if (n <= 20) { ans = Math.max(r, m.length); A.step(`A replacement can also add a missing kind: max(${r}, ${m.length}) = ${ans}.`, A.vars({ replacements: r, missing: m.length })); } else { const d = n - 20; let l = d; for (let c = 1; c < 3; c++) { const s = Math.min(R.filter(L => L % 3 === c - 1).length, Math.floor(l / c)); r -= s; l -= s * c; A.step(`Runs with remainder ${c - 1}: ${c} deletion${c > 1 ? 's' : ''} save${c > 1 ? '' : 's'} one replacement. Done ${s} time${s === 1 ? '' : 's'}.`, A.vars({ 'deletions left': l, replacements: r })); } r = Math.max(0, r - Math.floor(l / 3)); A.step('For the rest, three deletions save one replacement.', A.vars({ 'forced deletions': d, replacements: r, missing: m.length })); ans = d + Math.max(r, m.length); } A.step(`${ans} steps.`, A.text('Result', ans, 'ok'));
}
A.scenario('Too short', '"aA1"', () => run('aA1'));
A.scenario('Runs and a missing kind', '"aaa111"', () => run('aaa111'));
A.scenario('Too long', '23 characters', () => run('bbaaaaaaaaaaaaaaacccccc'));
""",
        ),
    ],
)
