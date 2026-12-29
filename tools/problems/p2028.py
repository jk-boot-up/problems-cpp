"""2028. Find Missing Observations"""

PROBLEM = dict(
    num=2028,
    slug='find-missing-observations',
    title='Find Missing Observations',
    diff='Medium',
    topic='Math',
    spec=r"""
Of `n + m` dice rolls, only the `m` values in `rolls` are known, and the average `mean` of all of them. Return `n` possible values from 1 to 6 for the missing rolls, or an empty array if there are none.

**Example**
```
[3,2,4,3], mean = 4, n = 2 → [6,6]
[1,5,6], mean = 3, n = 4   → [2,3,2,2]
[1,2,3,4], mean = 6, n = 4 → []
```

**Constraints**
* `1 <= n, m <= 10^5`
""",
    test=r"""
static MissingRolls solution;

static void check(const std::vector<int>& rolls, int mean, int n) {
    std::vector<int> found = solution.missingRolls(rolls, mean, n);
    expectEqual(n, std::ssize(found));
    int sum = 0;
    for (int r : rolls) sum += r;
    for (int r : found) {
        expectTrue(r >= 1 && r <= 6);
        sum += r;
    }
    expectEqual(mean * (n + static_cast<int>(rolls.size())), sum);
}

TEST(examples) {
    expectEqual({6, 6}, solution.missingRolls({3, 2, 4, 3}, 4, 2));
    check({1, 5, 6}, 3, 4);
    expectEqual({}, solution.missingRolls({1, 2, 3, 4}, 6, 4));
    expectEqual({}, solution.missingRolls({6, 6, 6}, 3, 1));
}
""",
    versions=[
        dict(
            name='Largest value first',
            idea='Give each roll as much as possible while leaving at least 1 for all others.',
            approach=r"""
**Greedy.** With `left` rolls still to come after this one, take `min(6, missing - left)`. If the value is below 1 or something remains at the end, there is no solution.

* Time: **O(n + m)** — one pass over each part.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class MissingRolls {
public:
    std::vector<int> missingRolls(const std::vector<int>& rolls, int mean, int n) {
        int missing = mean * (n + std::ssize(rolls));
        for (int r : rolls) missing -= r;
        std::vector<int> out(n);
        for (int i = 0; i < n; ++i) {
            out[i] = std::min(6, missing - (n - 1 - i));
            if (out[i] < 1) return {};
            missing -= out[i];
        }
        return missing == 0 ? out : std::vector<int>{};
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a, k, n) {
  let m = k * (n + a.length) - a.reduce((x, y) => x + y); const R = []; A.step(`The missing rolls must have the sum ${m}.`, A.arr('rolls', a), A.vars({ missing: m })); for (let i = 0; i < n; i++) { const v = Math.min(6, m - (n - 1 - i)); A.step(`Roll ${i}: ${m} minus 1 for each of the ${n - 1 - i} others allows ${m - (n - 1 - i)}, so take ${v}.`, A.arr('missing rolls', [...R, v], { hl: { [i]: v < 1 ? 'bad' : 'ok' } }), A.vars({ missing: m - v })); if (v < 1) { m = -1; break; } R.push(v); m -= v; } A.step(m ? (m > 0 ? `${m} cannot be distributed.` : 'There is not enough for everybody.') : 'Everything is distributed.', A.arr('Result', m ? [] : R, { noIdx: !!m }));
}
A.scenario('With a remainder', 'mean = 3, n = 4', () => run([1, 5, 6], 3, 4));
A.scenario('Not possible', 'mean = 6, n = 4', () => run([1, 2, 3, 4], 6, 4));
""",
        ),
        dict(
            name='Distribute evenly',
            idea='The missing sum is known; divide it by n and hand out the remainder.',
            approach=r"""
**Limits of the sum.** The missing rolls must add up to `mean · (n + m) - sum`. This is possible exactly if the value is between `n` and `6n`. Then every roll gets the quotient, and the first `remainder` rolls get one more.

* Time: **O(n + m)** — one pass over each part.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class MissingRolls {
public:
    std::vector<int> missingRolls(const std::vector<int>& rolls, int mean, int n) {
        int missing = mean * (n + std::ssize(rolls));
        for (int r : rolls) missing -= r;
        if (missing < n || missing > 6 * n) return {};
        std::vector<int> out(n);
        for (int i = 0; i < n; ++i) out[i] = missing / n + (i < missing % n ? 1 : 0);
        return out;
    }
};
""",
            trace=r"""
function run(a, k, n) {
  const s = a.reduce((x, y) => x + y), t = k * (n + a.length), m = t - s; A.step(`${a.length} known rolls with the sum ${s}.`, A.arr('rolls', a)); A.step(`All ${n + a.length} rolls together: ${k} · ${n + a.length} = ${t}. Missing: ${m}.`, A.vars({ total: t, known: s, missing: m })); const o = m >= n && m <= 6 * n; A.step(`${n} rolls can have a sum from ${n} to ${6 * n}: ${m} is ${o ? 'possible' : 'not possible'}.`, A.vars({ lowest: n, highest: 6 * n, missing: m })); if (!o) { A.step('There is no solution.', A.vars({ rolls: 'none' })); A.step('Empty array.', A.text('Result', '[]', 'bad')); return; } const q = Math.floor(m / n), r = m % n; A.step(`Everyone gets ${q}, and ${r} remain${r === 1 ? 's' : ''}.`, A.arr('missing rolls', new Array(n).fill(q))); const R = [...Array(n).keys()].map(i => q + (i < r ? 1 : 0)); A.step(r ? `One more for the first ${r}.` : 'Nothing is left to distribute.', A.arr('missing rolls', R, { hl: Object.fromEntries([...Array(r).keys()].map(i => [i, 'ok'])) })); A.step('Done.', A.arr('Result', R));
}
A.scenario('With a remainder', 'mean = 3, n = 4', () => run([1, 5, 6], 3, 4));
A.scenario('Not possible', 'mean = 6, n = 4', () => run([1, 2, 3, 4], 6, 4));
""",
        ),
    ],
)
