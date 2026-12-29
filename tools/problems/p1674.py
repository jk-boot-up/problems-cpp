"""1674. Minimum Moves to Make Array Complementary"""

PROBLEM = dict(
    num=1674,
    slug='minimum-moves-to-make-array-complementary',
    title='Minimum Moves to Make Array Complementary',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
`n` is even. One move replaces an element with any number from 1 to `limit`. All sums `nums[i] + nums[n - 1 - i]` must become equal. Return the smallest number of moves.

**Example**
```
[1,2,4,3], limit = 4 → 1
[1,2,2,1], limit = 2 → 2
[1,2,1,2], limit = 2 → 0
```

**Constraints**
* `2 <= n <= 10^5`, `limit <= 10^5`
""",
    test=r"""
static MakeComplementary solution;

TEST(examples) {
    expectEqual(1, solution.minMoves({1, 2, 4, 3}, 4));
    expectEqual(2, solution.minMoves({1, 2, 2, 1}, 2));
    expectEqual(0, solution.minMoves({1, 2, 1, 2}, 2));
}
""",
    versions=[
        dict(
            name='Test every target sum',
            idea='Add up the moves of all pairs for each possible sum.',
            approach=r"""
**Brute force.** For a target, a pair costs 0, 1 or 2 moves according to the same rules.

* Time: **O(n · limit)** — all pairs for all targets.
* Space: **O(1)**
""",
            code=r"""
class MakeComplementary {
public:
    int minMoves(const std::vector<int>& nums, int limit) {
        int n = std::ssize(nums), best = n;
        for (int target = 2; target <= 2 * limit; ++target) {
            int moves = 0;
            for (int i = 0; i < n / 2; ++i) {
                int a = nums[i], b = nums[n - 1 - i];
                if (a + b == target) continue;
                bool one = target > std::min(a, b) && target <= std::max(a, b) + limit;
                moves += one ? 1 : 2;
            }
            best = std::min(best, moves);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, L) {
  const n = a.length, P = [...Array(n / 2).keys()].map(i => [a[i], a[n - 1 - i]]); let b = n; A.step('Try every target sum.', A.arr('pairs', P.map(p => p.join(' + ')), { noIdx: true })); for (let t = 2; t <= 2 * L; t++) { const c = P.map(([x, y]) => (x + y === t ? 0 : t > Math.min(x, y) && t <= Math.max(x, y) + L ? 1 : 2)), s = c.reduce((x, y) => x + y); b = Math.min(b, s); A.step(`Target ${t}: ${c.join(' + ')} = ${s}.`, A.arr('pairs', P.map(p => p.join(' + ')), { noIdx: true, hl: Object.fromEntries(c.map((x, i) => [i, ['ok', 'cur', 'bad'][x]])) }), A.arr('moves', c, { noIdx: true }), A.vars({ best: b })); } A.step(`${b} move${b === 1 ? '' : 's'}.`, A.text('Result', b, 'ok'));
}
A.scenario('One move is enough', 'limit = 4', () => run([1, 2, 4, 3], 4));
""",
        ),
        dict(
            name='Difference array over the target sum',
            idea='For each pair, the number of moves is constant on a few ranges of the target sum.',
            approach=r"""
**Cost of a pair by target.** For a pair `a <= b`, the target `a + b` costs 0 moves. With one move, any target from `a + 1` to `b + limit` can be reached. All others need 2. Enter these changes into a difference array over the targets `2 … 2 · limit`; the smallest prefix sum is the answer.

* Time: **O(n + limit)** — four entries per pair, then one pass.
* Space: **O(limit)** — the difference array.
""",
            code=r"""
class MakeComplementary {
public:
    int minMoves(const std::vector<int>& nums, int limit) {
        int n = std::ssize(nums);
        std::vector<int> change(2 * limit + 2);
        for (int i = 0; i < n / 2; ++i) {
            int a = std::min(nums[i], nums[n - 1 - i]), b = std::max(nums[i], nums[n - 1 - i]);
            --change[a + 1];          // from 2 moves to 1
            --change[a + b];          // to 0
            ++change[a + b + 1];      // back to 1
            ++change[b + limit + 1];  // back to 2
        }
        int moves = n, best = n;
        for (int target = 2; target <= 2 * limit; ++target) {
            moves += change[target];
            best = std::min(best, moves);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a, L) {
  const n = a.length, d = new Array(2 * L + 2).fill(0), H = d.map((_, i) => i); A.step(`Without any information, each of the ${n / 2} pairs costs 2 moves.`, A.arr('nums', a), A.arr('change by target sum', d)); for (let i = 0; i < n / 2; i++) { const x = Math.min(a[i], a[n - 1 - i]), y = Math.max(a[i], a[n - 1 - i]); d[x + 1]--; d[x + y]--; d[x + y + 1]++; d[y + L + 1]++; A.step(`Pair ${a[i]}, ${a[n - 1 - i]}: 0 moves for ${x + y}, 1 move from ${x + 1} to ${y + L}.`, A.arr('nums', a, { hl: { [i]: 'cur', [n - 1 - i]: 'cur' } }), A.arr('change by target sum', d, { hl: { [x + 1]: 'sel', [x + y + 1]: 'alt', [y + L + 1]: 'bad', [x + y]: 'ok' } })); } let m = n, b = n; const M = H.map(() => ''); for (let t = 2; t <= 2 * L; t++) { m += d[t]; b = Math.min(b, m); M[t] = m; } A.step('The running sum gives the moves for every target.', A.arr('change by target sum', d), A.arr('moves by target sum', M, { hl: { [M.indexOf(b)]: 'ok' } })); A.step(`Best target ${M.indexOf(b)}: ${b} move${b === 1 ? '' : 's'}.`, A.text('Result', b, 'ok'));
}
A.scenario('One move is enough', 'limit = 4', () => run([1, 2, 4, 3], 4));
A.scenario('Three pairs', 'limit = 5', () => run([5, 1, 3, 3, 2, 4], 5));
""",
        ),
    ],
)
