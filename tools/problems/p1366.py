"""1366. Rank Teams by Votes"""

PROBLEM = dict(
    num=1366,
    slug='rank-teams-by-votes',
    title='Rank Teams by Votes',
    diff='Medium',
    topic='Sorting',
    spec=r"""
Each vote ranks all teams from best to worst. The team with the most first places wins; ties are broken by second places, and so on; if everything ties, alphabetically. Return the teams in order.

**Example**
```
["ABC","ACB","ABC","ACB","ACB"] → "ACB"
["WXYZ","XYZW"]                 → "XWYZ"
```

**Constraints**
* up to `1000` votes with up to 26 teams
""",
    test=r"""
static RankTeams solution;

TEST(examples) {
    expectEqual("ACB", solution.rankTeams({"ABC", "ACB", "ABC", "ACB", "ACB"}));
    expectEqual("XWYZ", solution.rankTeams({"WXYZ", "XYZW"}));
    expectEqual("ZMNAGUEDSJYLBOPHRQICWFXTVK", solution.rankTeams({"ZMNAGUEDSJYLBOPHRQICWFXTVK"}));
    expectEqual("ABC", solution.rankTeams({"BCA", "CAB", "CBA", "ABC", "ACB", "BAC"}));
}
""",
    versions=[
        dict(
            name='Stable sort from the last place',
            idea='Sort alphabetically, then by the last place, and so on up to the first.',
            approach=r"""
**Radix idea.** A stable sort keeps earlier results on ties. Sorting by the least important key first and by first places last gives the right order without a complicated comparator.

* Time: **O(v · n + n² log n)** — one sort for each of the `n` places.
* Space: **O(n²)** — the counts.
""",
            code=r"""
class RankTeams {
public:
    std::string rankTeams(const std::vector<std::string>& votes) {
        int n = std::ssize(votes[0]);
        std::vector<std::vector<int>> count(26, std::vector<int>(n));
        for (const std::string& v : votes)
            for (int p = 0; p < n; ++p) ++count[v[p] - 'A'][p];
        std::vector<char> teams;
        for (char c : votes[0]) teams.push_back(c);
        std::sort(teams.begin(), teams.end());
        for (int p = n - 1; p >= 0; --p) {
            int place = p;
            std::stable_sort(teams.begin(), teams.end(),
                             [&](char a, char b) { return -count[a - 'A'][place] < -count[b - 'A'][place]; });
        }
        std::string out;
        for (char c : teams) out += c;
        return out;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(V) {
  let T = [...V[0]].sort(); const n = T.length, c = Object.fromEntries(T.map(t => [t, T.map((_, p) => V.filter(v => v[p] === t).length)])); A.step('Start in alphabetical order.', A.arr('votes', V), A.grid('team and its places', T.map(t => [t, ...c[t]]))); for (let p = n - 1; p >= 0; p--) { T = T.slice().sort((a, b) => c[b][p] - c[a][p]); A.step(`Stable sort by place ${p + 1}.`, A.grid('team and its places', T.map(t => [t, ...c[t]]), { hl: Object.fromEntries(T.map((_, i) => [`${i},${p + 1}`, 'cur'])) })); } A.step(`Ranking: ${T.join('')}.`, A.text('Result', T.join(''), 'ok'));
}
A.scenario('Tie on first places', '["ABC","ACB","ABC","ACB","ACB"]', () => run(['ABC', 'ACB', 'ABC', 'ACB', 'ACB']));
""",
        ),
        dict(
            name='Sort by vote counts',
            idea='Count for each team how often it was put in each place, and compare teams by these rows.',
            approach=r"""
**One row per team.** `count[t][p]` is how many voters put team `t` in place `p`. A comparator goes through the places and returns the first difference, larger count first; without a difference the letter decides.

* Time: **O(v · n + n² log n)** — counting `v` votes, then sorting `n` teams with rows of length `n`; with at most 26 teams this is linear in the votes.
* Space: **O(n²)** — the counts, at most 26 × 26.
""",
            code=r"""
class RankTeams {
public:
    std::string rankTeams(const std::vector<std::string>& votes) {
        std::vector<std::vector<int>> count(26, std::vector<int>(26));  // team, position -> votes
        for (const std::string& v : votes) {
            for (int p = 0; p < std::ssize(v); ++p) ++count[v[p] - 'A'][p];
        }
        std::string teams = votes[0];
        std::sort(teams.begin(), teams.end(), [&](char a, char b) {
            const std::vector<int>&x = count[a - 'A'], &y = count[b - 'A'];
            return x != y ? x > y : a < b;  // vectors compare position by position
        });
        return teams;
    }
};
""",
            trace=r"""
function run(V) {
  const T = [...V[0]], n = T.length, c = Object.fromEntries(T.map(t => [t, new Array(n).fill(0)])), G = (o, hl) => A.grid('team: 1st place, 2nd place, …', o.map(t => [t, ...c[t]]), { hl }); A.step('Count the places of every team.', A.arr('votes', V)); V.forEach((v, i) => { [...v].forEach((t, p) => c[t][p]++); A.step(`Vote ${v}.`, A.arr('votes', V, { hl: { [i]: 'cur' } }), G(T, Object.fromEntries([...v].map((t, p) => [`${T.indexOf(t)},${p + 1}`, 'cur'])))); });
  const o = T.slice().sort((a, b) => { for (let p = 0; p < n; p++) if (c[a][p] !== c[b][p]) return c[b][p] - c[a][p]; return a < b ? -1 : 1; }); for (let i = 1; i < n; i++) { const a = o[i - 1], b = o[i], p = c[a].findIndex((x, k) => x !== c[b][k]); A.step(p < 0 ? `${a} and ${b} tie everywhere: alphabetical order.` : `${a} is ahead of ${b}: ${c[a][p]} to ${c[b][p]} in place ${p + 1}.`, G(o, { [`${i - 1},${p < 0 ? 0 : p + 1}`]: 'ok', [`${i},${p < 0 ? 0 : p + 1}`]: 'sel' })); }
  A.step(`Ranking: ${o.join('')}.`, A.text('Result', o.join(''), 'ok'));
}
A.scenario('Tie on first places', '["ABC","ACB","ABC","ACB","ACB"]', () => run(['ABC', 'ACB', 'ABC', 'ACB', 'ACB']));
A.scenario('Alphabetical tie', '["ABC","BCA","CAB"]', () => run(['ABC', 'BCA', 'CAB']));
""",
        ),
    ],
)
