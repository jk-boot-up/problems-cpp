"""997. Find the Town Judge"""

PROBLEM = dict(
    num=997,
    slug='find-the-town-judge',
    title='Find the Town Judge',
    diff='Easy',
    topic='Graph General',
    spec=r"""
In a town of `n` people, `trust[i] = [a, b]` means `a` trusts `b`. The judge trusts nobody, is trusted by everybody else, and there is
exactly one such person if any. Return the judge's label, or `-1`.

**Example**
```
n = 2, trust = [[1,2]]             → 2
n = 3, trust = [[1,3],[2,3]]       → 3
n = 3, trust = [[1,3],[2,3],[3,1]] → -1
```

**Constraints**
* `1 <= n <= 1000`
""",
    test=r"""
static FindTheTownJudge solution;

TEST(examples) {
    expectEqual(2, solution.findJudge(2, {{1, 2}}));
    expectEqual(3, solution.findJudge(3, {{1, 3}, {2, 3}}));
    expectEqual(-1, solution.findJudge(3, {{1, 3}, {2, 3}, {3, 1}}));
    expectEqual(1, solution.findJudge(1, {}));
}
""",
    versions=[
        dict(
            name='Matrix of trust',
            idea='Test for each person whether the row is empty and the column is full.',
            approach=r"""
**Direct translation.** The judge trusts nobody, so the row contains no mark. All others trust the judge, so the column contains `n - 1` marks.

* Time: **O(n² + t)** — for `t` pairs of trust.
* Space: **O(n²)** — the matrix.
""",
            code=r"""
class FindTheTownJudge {
public:
    int findJudge(int n, const std::vector<std::vector<int>>& trust) {
        std::vector<std::vector<bool>> trusts(n + 1, std::vector<bool>(n + 1));
        for (const std::vector<int>& t : trust) trusts[t[0]][t[1]] = true;
        for (int judge = 1; judge <= n; ++judge) {
            bool fits = true;
            for (int other = 1; other <= n; ++other)
                if (other != judge && (trusts[judge][other] || !trusts[other][judge])) fits = false;
            if (fits) return judge;
        }
        return -1;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(n, T) {
  const M = Array.from({ length: n }, () => Array(n).fill('')); T.forEach(([a, b]) => (M[a - 1][b - 1] = '✓')); A.step('Row a, column b: person a + 1 trusts person b + 1.', A.grid('trust', M)); for (let j = 0; j < n; j++) { const H = {}; let o = true; for (let k = 0; k < n; k++) { if (k === j) continue; const p = !M[j][k], q = !!M[k][j]; H[`${j},${k}`] = p ? 'sel' : 'bad'; H[`${k},${j}`] = q ? 'ok' : 'bad'; if (!p || !q) o = false; } A.step(`Person ${j + 1}: ${o ? 'trusts nobody and is trusted by all others' : M[j].some(Boolean) ? 'trusts somebody' : 'is not trusted by everybody'}.`, A.grid('trust', M, { hl: H })); if (o) { A.step(`${j + 1} is the judge.`, A.text('Result', j + 1, 'ok')); return; } } A.step('There is no judge.', A.text('Result', -1, 'bad'));
}
A.scenario('Judge exists', '4 people', () => run(4, [[1, 3], [1, 4], [2, 3], [2, 4], [4, 3]]));
A.scenario('No judge', '3 people', () => run(3, [[1, 3], [2, 3], [3, 1]]));
""",
        ),
        dict(
            name='Trust score',
            idea='The judge is trusted by everyone else and trusts nobody: in-degree n − 1 and out-degree 0.',
            approach=r"""
**Net trust score.** `score[b]++` for being trusted, `score[a]--` for trusting. Only the judge reaches `n - 1`.

* Time: **O(n + t)** — one pass over trust, one over people.
* Space: **O(n)** — the scores.
""",
            code=r"""
class FindTheTownJudge {
public:
    int findJudge(int n, const std::vector<std::vector<int>>& trust) {
        std::vector<int> score(n + 1);
        for (const std::vector<int>& t : trust) {
            --score[t[0]];
            ++score[t[1]];
        }
        for (int p = 1; p <= n; ++p) {
            if (score[p] == n - 1) return p;
        }
        return -1;
    }
};
""",
            trace=r"""
function run(n, trust) {
  const nodes = [...Array(n)].map((_, i) => ({ id: i + 1, label: i + 1 })), score = new Array(n + 1).fill(0);
  trust.forEach(([a, b]) => { score[a]--; score[b]++; });
  A.step('Each arrow a → b means a trusts b. Score: +1 for being trusted, −1 for trusting someone.', A.graph('trust', nodes, trust.map(([a, b]) => [a, b]), { directed: true }), A.arr('score (by person)', score.slice(1)));
  const j = score.findIndex((s, p) => p > 0 && s === n - 1);
  A.step(j > 0 ? `Person ${j} has score ${n - 1}: trusted by everyone else, trusting no one. The judge.` : `Nobody reaches ${n - 1}, so there is no judge.`, A.graph('trust', nodes, trust.map(([a, b]) => [a, b]), { directed: true, hl: j > 0 ? { [j]: 'ok' } : {} }), A.text('Result', j > 0 ? j : -1, j > 0 ? 'ok' : 'bad'));
}
A.scenario('Judge exists', 'n = 4, trust = [[1,3],[1,4],[2,3],[2,4],[4,3]]', () => run(4, [[1, 3], [1, 4], [2, 3], [2, 4], [4, 3]]));
""",
        ),
    ],
)
