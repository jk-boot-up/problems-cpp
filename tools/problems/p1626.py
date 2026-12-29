"""1626. Best Team With No Conflicts"""

PROBLEM = dict(
    num=1626,
    slug='best-team-with-no-conflicts',
    title='Best Team With No Conflicts',
    diff='Medium',
    topic='Fenwick Tree',
    spec=r"""
A team must not contain a younger player with a strictly higher score than an older one; equal ages never conflict. Return the largest total score of a team.

**Example**
```
scores = [1,3,5,10,15], ages = [1,2,3,4,5] → 34
scores = [4,5,6,5], ages = [2,1,2,1]       → 16
scores = [1,2,3,5], ages = [8,9,10,1]      → 6
```

**Constraints**
* up to `1000` players, scores up to `10^6`
""",
    test=r"""
static BestTeam solution;

TEST(examples) {
    expectEqual(34, solution.bestTeamScore({1, 3, 5, 10, 15}, {1, 2, 3, 4, 5}));
    expectEqual(16, solution.bestTeamScore({4, 5, 6, 5}, {2, 1, 2, 1}));
    expectEqual(6, solution.bestTeamScore({1, 2, 3, 5}, {8, 9, 10, 1}));
    expectEqual(20, solution.bestTeamScore({5, 5, 5, 5}, {3, 1, 2, 1}));
}
""",
    versions=[
        dict(
            name='Look at all earlier players',
            idea='Like the longest increasing subsequence, but with sums.',
            approach=r"""
**Quadratic DP.** In the sorted order, `team[i]` is the score of player `i` plus the best `team[j]` of an earlier player with a score that is not higher.

* Time: **O(n²)** — all earlier players for each one.
* Space: **O(n)** — order and table.
""",
            code=r"""
class BestTeam {
public:
    int bestTeamScore(const std::vector<int>& scores, const std::vector<int>& ages) {
        int n = std::ssize(scores), best = 0;
        std::vector<std::vector<int>> players(n);
        for (int i = 0; i < n; ++i) players[i] = {ages[i], scores[i]};
        std::stable_sort(players.begin(), players.end(), [](const std::vector<int>& a, const std::vector<int>& b) {
            return a[0] != b[0] ? a[0] < b[0] : a[1] < b[1];
        });
        std::vector<int> team(n);
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < i; ++j)
                if (players[j][1] <= players[i][1]) team[i] = std::max(team[i], team[j]);
            team[i] += players[i][1];
            best = std::max(best, team[i]);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(S, G) {
  const P = S.map((s, i) => [G[i], s]).sort((a, b) => a[0] - b[0] || a[1] - b[1]), L = P.map(p => p.join(': ')), T = P.map(() => ''); let b = 0; A.step('Sort the players by age, then by score.', A.arr('age: score', L)); P.forEach(([g, s], i) => { let k = -1; for (let j = 0; j < i; j++) if (P[j][1] <= s && (k < 0 || T[j] > T[k])) k = j; T[i] = s + (k < 0 ? 0 : T[k]); b = Math.max(b, T[i]); A.step(k < 0 ? `Score ${s}: no earlier player fits.` : `Score ${s}: extend the team of player ${k}: ${T[k]} + ${s} = ${T[i]}.`, A.arr('age: score', L, { hl: { [i]: 'cur', [k]: 'ok' } }), A.arr('team', T, { hl: { [i]: 'cur', [k]: 'ok' } }), A.vars({ best: b })); }); A.step(`Best team: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Equal ages', '4 players', () => run([4, 5, 6, 5], [2, 1, 2, 1]));
""",
        ),
        dict(
            name='Prefix maxima in a Fenwick tree',
            idea='In the order of age, each player extends the best team whose highest score is not above their own.',
            approach=r"""
**Sort by age, then by score.** A valid team is now a sequence with scores that never fall. The best team that ends with score `s` is `s` plus the best one that ends with a score of at most `s`. A Fenwick tree over the ranks of the scores gives this prefix maximum.

* Time: **O(n log n)** — sorting, then one query and one update per player.
* Space: **O(n)** — order, ranks and tree.
""",
            code=r"""
class BestTeam {
public:
    int bestTeamScore(const std::vector<int>& scores, const std::vector<int>& ages) {
        int n = std::ssize(scores);
        std::vector<int> sorted = scores, tree(n + 1), order(n);
        std::sort(sorted.begin(), sorted.end());
        std::iota(order.begin(), order.end(), 0);
        std::sort(order.begin(), order.end(),
                  [&](int a, int b) { return ages[a] != ages[b] ? ages[a] < ages[b] : scores[a] < scores[b]; });
        int best = 0;
        for (int p : order) {
            // 1-based position of the last equal score, so equal scores share one rank
            int rank = static_cast<int>(std::upper_bound(sorted.begin(), sorted.end(), scores[p]) - sorted.begin());
            int team = 0;
            for (int i = rank; i > 0; i &= i - 1) team = std::max(team, tree[i]);
            team += scores[p];
            for (int i = rank; i <= n; i += i & -i) tree[i] = std::max(tree[i], team);
            best = std::max(best, team);
        }
        return best;
    }
};
""",
            trace=r"""
function run(S, G) {
  const O = S.map((_, i) => i).sort((a, b) => G[a] - G[b] || S[a] - S[b]), V = [...new Set(S)].sort((a, b) => a - b), B = V.map(() => 0); let b = 0; A.step('Sort the players by age, then by score.', A.arr('age: score', O.map(i => `${G[i]}: ${S[i]}`), { noIdx: true })); A.step('For each score: the best team that ends with it.', A.arr('score', V, { noIdx: true }), A.arr('best team', B, { noIdx: true })); O.forEach((p, k) => { const r = V.indexOf(S[p]), m = Math.max(...B.slice(0, r + 1)), t = m + S[p]; B[r] = Math.max(B[r], t); b = Math.max(b, t); A.step(`Age ${G[p]}, score ${S[p]}: best team up to this score has ${m}, together ${t}.`, A.arr('age: score', O.map(i => `${G[i]}: ${S[i]}`), { noIdx: true, hl: { [k]: 'cur' } }), A.arr('score', V, { noIdx: true, range: [0, r] }), A.arr('best team', B, { noIdx: true, range: [0, r], hl: { [r]: 'ok' } }), A.vars({ best: b })); }); A.step(`Best team: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Equal ages', '4 players', () => run([4, 5, 6, 5], [2, 1, 2, 1]));
A.scenario('Young star or old team', '5 players', () => run([1, 2, 3, 5, 4], [8, 9, 10, 1, 9]));
""",
        ),
    ],
)
