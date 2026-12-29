"""877. Stone Game"""

PROBLEM = dict(
    num=877,
    slug='stone-game',
    title='Stone Game',
    diff='Medium',
    topic='Math',
    spec=r"""
An even number of piles stands in a row, with an odd total of stones. Alice and Bob take turns, Alice first; each takes the whole first or last pile. Whoever has more stones wins. Return whether Alice wins if both play as well as possible.

**Example**
```
[5,3,4,5] → true
[3,7,2,3] → true
```

**Constraints**
* `2 <= piles.length <= 500`
""",
    test=r"""
static StoneGame solution;

TEST(examples) {
    expectTrue(solution.stoneGame({5, 3, 4, 5}));
    expectTrue(solution.stoneGame({3, 7, 2, 3}));
    expectTrue(solution.stoneGame({1, 2}));
}
""",
    versions=[
        dict(
            name='Best difference per interval',
            idea='Compute how many stones the player to move can be ahead at the end.',
            approach=r"""
**Game DP.** `lead[i][j]` is the best difference for the player who moves with the piles `i … j` left. After taking one end, the opponent has the lead of the rest, so subtract it. This also works for variants of the game without the trick, for example with an odd number of piles.

* Time: **O(n²)** — two choices per interval.
* Space: **O(n²)** — the table.
""",
            code=r"""
class StoneGame {
public:
    bool stoneGame(const std::vector<int>& piles) {
        int n = std::ssize(piles);
        std::vector<std::vector<int>> lead(n, std::vector<int>(n));
        for (int i = n - 1; i >= 0; --i) {
            lead[i][i] = piles[i];
            for (int j = i + 1; j < n; ++j) lead[i][j] = std::max(piles[i] - lead[i + 1][j], piles[j] - lead[i][j - 1]);
        }
        return lead[0][n - 1] > 0;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(p) {
  const n = p.length, D = p.map(() => p.map(() => '')); A.step('Best lead of the player to move, for all intervals.', A.arr('piles', p)); for (let i = n - 1; i >= 0; i--) { D[i][i] = p[i]; for (let j = i + 1; j < n; j++) { const a = p[i] - D[i + 1][j], b = p[j] - D[i][j - 1]; D[i][j] = Math.max(a, b); A.step(`Piles ${i} to ${j}: left ${p[i]} − (${D[i + 1][j]}) = ${a}, right ${p[j]} − (${D[i][j - 1]}) = ${b}.`, A.arr('piles', p, { range: [i, j], hl: { [a >= b ? i : j]: 'ok' } }), A.grid('lead', D, { hl: { [`${i},${j}`]: 'cur' } })); } } const w = D[0][n - 1]; A.step(`Alice is ahead by ${w}.`, A.text('Result', w > 0, w > 0 ? 'ok' : 'bad'));
}
A.scenario('Four piles', '[3,7,2,3]', () => run([3, 7, 2, 3]));
""",
        ),
        dict(
            name='The first player chooses the color',
            idea='Alice can take all piles with an even index or all with an odd index, whichever is worth more.',
            approach=r"""
**Strategy argument.** At Alice's turn, the two ends always have different parity: one even and one odd index. If she takes an even one, only odd ones are at both ends for Bob, and vice versa. So she can force either all even or all odd piles. The total is odd, so one of the two groups is larger.

* Time: **O(1)** — the answer is always true.
* Space: **O(1)**
""",
            code=r"""
class StoneGame {
public:
    bool stoneGame(const std::vector<int>& /* piles */) { return true; }
};
""",
            trace=r"""
function run(p) {
  const n = p.length, S = [0, 1].map(k => p.filter((_, i) => i % 2 === k).reduce((a, b) => a + b, 0)), w = S[0] > S[1] ? 0 : 1, N = ['even', 'odd'][w], P = h => Object.fromEntries(p.map((_, i) => [i, i % 2 ? 'alt' : 'sel'])); A.step(`Even indices hold ${S[0]} stones, odd ones ${S[1]}.`, A.arr('piles', p, { hl: P() })); let l = 0, r = n - 1, a = 0, b = 0; while (l < r) { const L = l % 2 === w, i = L ? l : r; a += p[i]; if (L) l++; else r--; A.step(`Alice takes the ${N} index ${i}. Now both ends have ${w ? 'even' : 'odd'} indices.`, A.arr('piles', p, { range: [l, r], hl: { [i]: 'ok' } }), A.vars({ Alice: a, Bob: b })); const j = p[l] >= p[r] ? l : r; b += p[j]; if (j === l) l++; else r--; A.step(`Bob has to take one of them: index ${j}.`, l <= r ? A.arr('piles', p, { range: [l, r], hl: { [j]: 'bad' } }) : A.arr('piles', p, { hl: { [j]: 'bad' } }), A.vars({ Alice: a, Bob: b })); } A.step(`Alice has ${a}, Bob ${b}.`, A.text('Result', true, 'ok'));
}
A.scenario('Four piles', '[3,7,2,3]', () => run([3, 7, 2, 3]));
A.scenario('Six piles', '[5,1,8,2,9,4]', () => run([5, 1, 8, 2, 9, 4]));
""",
        ),
    ],
)
