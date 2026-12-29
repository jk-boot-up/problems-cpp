"""1000. Minimum Cost to Merge Stones"""

PROBLEM = dict(
    num=1000,
    slug='minimum-cost-to-merge-stones',
    title='Minimum Cost to Merge Stones',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
One move merges exactly `k` neighbouring piles into one and costs the number of stones in them. Return the lowest total cost to get a single pile, or `-1`.

**Example**
```
[3,2,4,1], k = 2   → 20
[3,2,4,1], k = 3   → -1
[3,5,1,2,6], k = 3 → 25
```

**Constraints**
* up to `30` piles, `2 <= k <= 30`
""",
    test=r"""
static MergeStones solution;

TEST(examples) {
    expectEqual(20, solution.mergeStones({3, 2, 4, 1}, 2));
    expectEqual(-1, solution.mergeStones({3, 2, 4, 1}, 3));
    expectEqual(25, solution.mergeStones({3, 5, 1, 2, 6}, 3));
    expectEqual(0, solution.mergeStones({7}, 5));
}
""",
    versions=[
        dict(
            name='Number of piles as a state',
            idea='Ask for the cost to turn an interval into exactly m piles.',
            approach=r"""
**Recursion with memory.** One pile: first make `k` piles, then merge them. Several piles: the left part becomes one pile, the rest `m - 1` piles. This follows the rules directly, with one dimension more.

* Time: **O(n³)** — `n² · k` states with `n / k` split positions.
* Space: **O(n² · k)** — the memory.
""",
            code=r"""
class MergeStones {
    static constexpr int NONE = 1'000'000;
    std::vector<int> prefix;
    std::vector<std::vector<std::vector<std::optional<int>>>> memo;
    int k = 0;

public:
    int mergeStones(const std::vector<int>& stones, int k) {
        int n = std::ssize(stones);
        this->k = k;
        prefix = std::vector<int>(n + 1);
        for (int i = 0; i < n; ++i) prefix[i + 1] = prefix[i] + stones[i];
        memo = std::vector<std::vector<std::vector<std::optional<int>>>>(
            n, std::vector<std::vector<std::optional<int>>>(n, std::vector<std::optional<int>>(k + 1)));
        int cost = piles(0, n - 1, 1);
        return cost >= NONE ? -1 : cost;
    }

private:
    int piles(int i, int j, int m) {
        if (i == j) return m == 1 ? 0 : NONE;
        if (m > j - i + 1) return NONE;
        if (memo[i][j][m].has_value()) return *memo[i][j][m];
        int best = NONE;
        if (m == 1) best = std::min(NONE, piles(i, j, k) + prefix[j + 1] - prefix[i]);
        else
            for (int mid = i; mid < j; mid += k - 1) best = std::min(best, piles(i, mid, 1) + piles(mid + 1, j, m - 1));
        memo[i][j][m] = best;
        return best;
    }
};
""",
            tc='n3',
            sc='n3',
            trace=r"""
function run(a, k) {
  const n = a.length, M = {}, N = 1e6, P = [0]; a.forEach(x => P.push(P.at(-1) + x)); A.step(`Cost to turn piles 0 to ${n - 1} into one pile?`, A.arr('stones', a)); const f = (i, j, m) => { if (i === j) return m === 1 ? 0 : N; if (m > j - i + 1) return N; const q = `${i}–${j} into ${m}`; if (q in M) return M[q]; let b = N; if (m === 1) b = Math.min(N, f(i, j, k) + P[j + 1] - P[i]); else for (let c = i; c < j; c += k - 1) b = Math.min(b, f(i, c, 1) + f(c + 1, j, m - 1)); M[q] = b; if (b < N) A.step(m === 1 ? `Piles ${i} to ${j}: ${k} piles cost ${b - P[j + 1] + P[i]}, the merge ${P[j + 1] - P[i]}, together ${b}.` : `Piles ${i} to ${j} into ${m} piles: ${b}.`, A.arr('stones', a, { range: [i, j] }), A.map('memory', Object.fromEntries(Object.entries(M).filter(e => e[1] < N)), { hl: q })); return b; }; const r = f(0, n - 1, 1); A.step(r < N ? `Lowest cost ${r}.` : 'Impossible.', A.text('Result', r < N ? r : -1, r < N ? 'ok' : 'bad'));
}
A.scenario('Groups of three', 'k = 3', () => run([3, 5, 1, 2, 6], 3));
""",
        ),
        dict(
            name='Merge as far as possible',
            idea='For each interval, the number of piles that remain is fixed; only the cost must be minimized.',
            approach=r"""
**Interval DP.** Each move removes `k - 1` piles, so one pile is possible only if `(n - 1) % (k - 1) == 0`. `cost[i][j]` is the lowest cost to reduce the interval as far as possible. Split it so that the left part becomes exactly one pile: its length is 1, k, 2k-1, …. If the whole interval can become one pile, add one last merge with the sum of all its stones.

* Time: **O(n³ / k)** — intervals times split positions.
* Space: **O(n²)** — the table.
""",
            code=r"""
class MergeStones {
public:
    int mergeStones(const std::vector<int>& stones, int k) {
        int n = std::ssize(stones);
        if ((n - 1) % (k - 1) != 0) return -1;
        std::vector<int> prefix(n + 1);
        for (int i = 0; i < n; ++i) prefix[i + 1] = prefix[i] + stones[i];
        std::vector<std::vector<int>> cost(n, std::vector<int>(n));
        for (int width = k - 1; width < n; ++width) {
            for (int i = 0; i + width < n; ++i) {
                int j = i + width;
                cost[i][j] = INT_MAX;
                for (int mid = i; mid < j; mid += k - 1)
                    cost[i][j] = std::min(cost[i][j], cost[i][mid] + cost[mid + 1][j]);
                if (width % (k - 1) == 0) cost[i][j] += prefix[j + 1] - prefix[i];
            }
        }
        return cost[0][n - 1];
    }
};
""",
            trace=r"""
function run(a, k) {
  const n = a.length; A.step(`Merge ${k} neighbouring piles per move.`, A.arr('stones', a)); if ((n - 1) % (k - 1)) { A.step(`Each move removes ${k - 1} piles, but ${n - 1} must disappear.`, A.arr('stones', a)); for (let m = n; m >= 1; m -= k - 1) A.step(`${m} piles${m < k ? ': no further move is possible' : ''}.`, A.vars({ piles: m, k })); A.step('One pile is impossible.', A.text('Result', -1, 'bad')); return; } const C = a.map(() => a.map(() => 0)), S = () => C.map((r, i) => r.map((x, j) => (j < i ? '' : x))); for (let w = k - 1; w < n; w++) for (let i = 0; i + w < n; i++) { const j = i + w; let b = Infinity, y = i; for (let m = i; m < j; m += k - 1) if (C[i][m] + C[m + 1][j] < b) { b = C[i][m] + C[m + 1][j]; y = m; } const s = w % (k - 1) ? 0 : a.slice(i, j + 1).reduce((x, z) => x + z); C[i][j] = b + s; A.step(`Piles ${i} to ${j}: split after ${y}, ${C[i][y]} + ${C[y + 1][j]}${s ? `, plus the last merge ${s}` : ', no complete merge'} = ${C[i][j]}.`, A.arr('stones', a, { range: [i, j] }), A.grid('cost', S(), { hl: { [`${i},${j}`]: 'cur', [`${i},${y}`]: 'ok', [`${y + 1},${j}`]: 'ok' } })); } A.step(`Lowest cost ${C[0][n - 1]}.`, A.text('Result', C[0][n - 1], 'ok'));
}
A.scenario('Pairs', 'k = 2', () => run([3, 2, 4, 1], 2));
A.scenario('Groups of three', 'k = 3', () => run([3, 5, 1, 2, 6], 3));
A.scenario('Number of piles does not fit', 'k = 3', () => run([3, 2, 4, 1], 3));
""",
        ),
    ],
)
