"""3494. Find the Minimum Amount of Time to Brew Potions"""

PROBLEM = dict(
    num=3494,
    slug='find-the-minimum-amount-of-time-to-brew-potions',
    title='Find the Minimum Amount of Time to Brew Potions',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
Wizard `i` needs `skill[i] * mana[j]` for potion `j`. Every potion goes through all wizards in order without waiting anywhere, and the potions are brewed in order. Return the smallest total time.

**Example**
```
skill = [1,5,2,4], mana = [5,1,4,2] → 110
skill = [1,1,1], mana = [1,1,1]     → 5
skill = [1,2,3,4], mana = [1,2]     → 21
```

**Constraints**
* `1 <= n, m <= 5000`, values up to `5000`
""",
    test=r"""
static BrewPotions solution;

TEST(examples) {
    expectEqual(110LL, solution.minTime({1, 5, 2, 4}, {5, 1, 4, 2}));
    expectEqual(5LL, solution.minTime({1, 1, 1}, {1, 1, 1}));
    expectEqual(21LL, solution.minTime({1, 2, 3, 4}, {1, 2}));
    expectEqual(25000000LL, solution.minTime({5000}, {5000}));
}
""",
    versions=[
        dict(
            name='Finish time of every wizard',
            idea='Go forward to find the finish of the potion and backward to correct the times of all wizards.',
            approach=r"""
**Simulation in two passes.** Going forward, each wizard begins when both the potion and the wizard are ready. This may contain waiting, but the time at the last wizard is right. Going backward from there, every wizard must finish exactly when the next one begins.

* Time: **O(n · m)** — two passes per potion.
* Space: **O(n)** — one time per wizard.
""",
            code=r"""
class BrewPotions {
public:
    long long minTime(const std::vector<int>& skill, const std::vector<int>& mana) {
        int n = std::ssize(skill);
        std::vector<long long> done(n);
        for (int m : mana) {
            long long t = 0;
            for (int i = 0; i < n; ++i) t = std::max(t, done[i]) + static_cast<long long>(skill[i]) * m;
            done[n - 1] = t;
            for (int i = n - 2; i >= 0; --i) done[i] = done[i + 1] - static_cast<long long>(skill[i + 1]) * m;
        }
        return done[n - 1];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(S, M) {
  const n = S.length, D = new Array(n).fill(0); A.step('Nobody has worked yet.', A.arr('skill', S), A.arr('mana', M), A.arr('done at', D)); M.forEach((m, j) => { let t = 0; const F = S.map((s, i) => (t = Math.max(t, D[i]) + s * m)); A.step(`Potion ${j}, forward: the last wizard finishes at ${t}.`, A.arr('mana', M, { hl: { [j]: 'cur' } }), A.arr('done with waiting', F, { hl: { [n - 1]: 'ok' } })); D[n - 1] = t; for (let i = n - 2; i >= 0; i--) D[i] = D[i + 1] - S[i + 1] * m; A.step(`Potion ${j}, backward: times without waiting.`, A.arr('mana', M, { hl: { [j]: 'cur' } }), A.arr('done at', D, { hl: Object.fromEntries(D.map((x, i) => [i, x === F[i] ? '' : 'alt'])) })); }); A.step(`All potions are ready at ${D[n - 1]}.`, A.text('Result', D[n - 1], 'ok'));
}
A.scenario('Four potions', 'four wizards', () => run([1, 5, 2, 4], [5, 1, 4, 2]));
""",
        ),
        dict(
            name='Shortest distance between starts',
            idea='A potion may start as soon as it never catches up with the one before it.',
            approach=r"""
**Compare two neighbouring potions.** Let `before(i)` be the sum of the skills before wizard `i`. If potion `j` starts `d` after potion `j - 1`, then wizard `i` is free in time if `d + before(i) · mana[j] >= before(i + 1) · mana[j-1]`. The largest of these differences is the smallest valid `d`. The total is the sum of all `d` plus the duration of the last potion.

* Time: **O(n · m)** — all wizards for each potion.
* Space: **O(1)**
""",
            code=r"""
class BrewPotions {
public:
    long long minTime(const std::vector<int>& skill, const std::vector<int>& mana) {
        long long start = 0, sum = 0;
        for (int s : skill) sum += s;
        for (int j = 1; j < std::ssize(mana); ++j) {
            long long before = 0, wait = 0;
            for (int s : skill) {
                wait = std::max(wait, (before + s) * mana[j - 1] - before * mana[j]);
                before += s;
            }
            start += wait;
        }
        return start + sum * mana.back();
    }
};
""",
            trace=r"""
function run(S, M) {
  const P = [0]; S.forEach(s => P.push(P.at(-1) + s)); const sum = P.at(-1); let t = 0; A.step('Potions follow each other through all wizards.', A.arr('skill', S), A.arr('mana', M)); A.step('Skill sum before each wizard.', A.arr('skill', S), A.arr('sum before', P.slice(0, -1))); for (let j = 1; j < M.length; j++) { const D = S.map((s, i) => P[i + 1] * M[j - 1] - P[i] * M[j]), w = Math.max(...D), k = D.indexOf(w); A.step(`Potion ${j}: the wizards finish potion ${j - 1} at these times after its start and get the new one after these.`, A.arr('previous potion finished', S.map((_, i) => P[i + 1] * M[j - 1])), A.arr('new potion on the way for', S.map((_, i) => P[i] * M[j])), A.arr('mana', M, { hl: { [j]: 'cur', [j - 1]: 'alt' } })); t += w; A.step(`The largest difference is ${w} at wizard ${k}: start potion ${j} at ${t}.`, A.arr('difference', D, { hl: { [k]: 'ok' } }), A.vars({ start: t })); } A.step(`The last potion takes ${sum} × ${M.at(-1)} = ${sum * M.at(-1)}: ${t} + ${sum * M.at(-1)} = ${t + sum * M.at(-1)}.`, A.text('Result', t + sum * M.at(-1), 'ok'));
}
A.scenario('Four potions', 'four wizards', () => run([1, 5, 2, 4], [5, 1, 4, 2]));
A.scenario('Two potions', 'four wizards', () => run([1, 2, 3, 4], [1, 2]));
""",
        ),
    ],
)
