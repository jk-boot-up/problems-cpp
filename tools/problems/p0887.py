"""887. Super Egg Drop"""

PROBLEM = dict(
    num=887,
    slug='super-egg-drop',
    title='Super Egg Drop',
    diff='Hard',
    topic='Dynamic Programming',
    spec=r"""
With `k` eggs, find the highest floor (from 0 to `n`) from which an egg survives a fall. Broken eggs are lost, others can be reused. Return the fewest moves that are sufficient in every case.

**Example**
```
k = 1, n = 2  → 2
k = 2, n = 6  → 3
k = 3, n = 14 → 4
```

**Constraints**
* `1 <= k <= 100`, `1 <= n <= 10^4`
""",
    test=r"""
static SuperEggDrop solution;

TEST(examples) {
    expectEqual(2, solution.superEggDrop(1, 2));
    expectEqual(3, solution.superEggDrop(2, 6));
    expectEqual(4, solution.superEggDrop(3, 14));
    expectEqual(14, solution.superEggDrop(2, 100));
    expectEqual(14, solution.superEggDrop(100, 10000));
}
""",
    versions=[
        dict(
            name='Moves for each number of floors',
            idea='Choose the best floor for every building height and search it with bisection.',
            approach=r"""
**The direct DP.** `moves[e][f] = 1 + min over x of max(moves[e-1][x-1], moves[e][f-x])`. With growing `x`, the first part rises and the second falls, so the best `x` is where they cross. Only the row for one egg less is needed.

* Time: **O(k · n · log n)** — a binary search for each state.
* Space: **O(n)** — two rows.
""",
            code=r"""
class SuperEggDrop {
public:
    int superEggDrop(int k, int n) {
        std::vector<int> moves(n + 1);
        for (int f = 0; f <= n; ++f) moves[f] = f;  // one egg: floor by floor
        for (int e = 2; e <= k; ++e) {
            std::vector<int> fewer = moves;
            moves = std::vector<int>(n + 1);
            for (int f = 1; f <= n; ++f) {
                int lo = 1, hi = f;  // first floor where breaking is at least as bad
                while (lo < hi) {
                    int x = std::midpoint(lo, hi);
                    if (fewer[x - 1] >= moves[f - x]) hi = x;
                    else lo = x + 1;
                }
                int best = std::max(fewer[lo - 1], moves[f - lo]);
                if (lo > 1) best = std::min(best, std::max(fewer[lo - 2], moves[f - lo + 1]));
                moves[f] = 1 + best;
            }
        }
        return moves[n];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(k, n) {
  let M = [...Array(n + 1).keys()]; A.step('With one egg, go up floor by floor.', A.arr('1 egg: moves by floors', M)); for (let e = 2; e <= k; e++) { const P = M; M = [0]; for (let f = 1; f <= n; f++) { let b = Infinity, y = 0; for (let x = 1; x <= f; x++) { const w = Math.max(P[x - 1], M[f - x]); if (w < b) { b = w; y = x; } } M[f] = b + 1; A.step(`${e} eggs, ${f} floor${f > 1 ? 's' : ''}: drop from ${y}. Broken: ${P[y - 1]}, whole: ${M[f - y]}, so ${M[f]}.`, A.arr(`${e - 1} egg${e > 2 ? 's' : ''}`, P, { hl: { [y - 1]: 'alt' } }), A.arr(`${e} eggs`, M, { hl: { [f - y]: 'alt', [f]: 'ok' } })); } } A.step(`${M[n]} moves.`, A.text('Result', M[n], 'ok'));
}
A.scenario('Two eggs', 'n = 10', () => run(2, 10));
""",
        ),
        dict(
            name='Floors that m moves can cover',
            idea='Ask the opposite question: how many floors can be checked with m moves and e eggs?',
            approach=r"""
**Reverse the DP.** `floors[e]` is the number of floors that can be decided with the moves so far and `e` eggs. One more move on some floor: if the egg breaks, `floors[e - 1]` floors below can still be decided; if not, `floors[e]` above. Together with the floor itself: `floors[e] + floors[e - 1] + 1`. Stop as soon as `n` floors are covered.

* Time: **O(k · m)** — `m` is the answer: at most `n` with one egg, about `log n` with many.
* Space: **O(k)** — one number per egg.
""",
            code=r"""
class SuperEggDrop {
public:
    int superEggDrop(int k, int n) {
        std::vector<int> floors(k + 1);
        int moves = 0;
        for (; floors[k] < n; ++moves)
            for (int e = k; e > 0; --e) floors[e] += floors[e - 1] + 1;
        return moves;
    }
};
""",
            trace=r"""
function run(k, n) {
  const F = new Array(k + 1).fill(0); let m = 0; A.step(`How many moves are needed to cover ${n} floors?`, A.arr('floors by eggs', F)); while (F[k] < n) { const O = F.slice(); m++; for (let e = k; e; e--) F[e] += F[e - 1] + 1; A.step(`Move ${m}: with ${k} egg${k > 1 ? 's' : ''}, ${O[k]} above + ${O[k - 1]} below + 1 = ${F[k]}.`, A.arr('before', O), A.arr('floors by eggs', F, { hl: { [k]: F[k] >= n ? 'ok' : 'cur' } }), A.vars({ moves: m })); } A.step(`${F[k]} floors are at least ${n}.`, A.vars({ moves: m })); A.step(`${m} moves.`, A.text('Result', m, 'ok'));
}
A.scenario('Three eggs', 'n = 14', () => run(3, 14));
A.scenario('Two eggs', 'n = 36', () => run(2, 36));
""",
        ),
    ],
)
