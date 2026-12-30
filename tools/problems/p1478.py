"""1478. Allocate Mailboxes"""

PROBLEM = dict(
    num=1478,
    slug='allocate-mailboxes',
    title='Allocate Mailboxes',
    diff='Hard',
    topic='Dynamic Programming',
    spec=r"""
Place `k` mailboxes along a street with the given houses. Return the smallest possible sum of the distances from each house to its nearest mailbox.

**Example**
```
[1,4,8,10,20], k = 3  → 5
[2,3,5,12,18], k = 2  → 9
```

**Constraints**
* `1 <= k <= n <= 100`
""",
    test=r"""
static AllocateMailboxes solution;

TEST(examples) {
    expectEqual(5, solution.minDistance({1, 4, 8, 10, 20}, 3));
    expectEqual(9, solution.minDistance({2, 3, 5, 12, 18}, 2));
    expectEqual(8, solution.minDistance({7, 4, 6, 1}, 1));
    expectEqual(0, solution.minDistance({3, 6, 14, 10}, 4));
}
""",
    versions=[
        dict(
            name='Try all groups',
            idea='Choose the first group, then serve the rest with one mailbox less.',
            approach=r"""
**Recursion.** The distance to the median is computed anew for each group, and the same suffixes are solved repeatedly.

* Time: **O(n · 2^n)** — all ways to set the borders between groups.
* Space: **O(n)** — sorted copy and recursion depth.
""",
            code=r"""
class AllocateMailboxes {
public:
    int minDistance(const std::vector<int>& houses, int k) {
        std::vector<int> h = houses;
        std::sort(h.begin(), h.end());
        return serve(h, 0, k);
    }

private:
    int serve(const std::vector<int>& h, int from, int k) {
        if (from == std::ssize(h)) return 0;
        if (k == 0) return INT_MAX;
        int best = INT_MAX;
        for (int to = from; to < std::ssize(h); ++to) {
            int rest = serve(h, to + 1, k - 1);
            if (rest == INT_MAX) continue;
            int median = h[std::midpoint(from, to)];
            for (int i = from; i <= to; ++i) rest += std::abs(h[i] - median);
            best = std::min(best, rest);
        }
        return best;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(H, k) {
  const h = H.slice().sort((a, b) => a - b), C = []; let b = Infinity; A.step('Sort the houses and try all groups.', A.arr('houses', h)); const g = (s, S, M) => { if (s === h.length) { const v = S.reduce((x, y) => x + y, 0), o = v < b; b = Math.min(b, v); A.step(`Mailbox${M.length > 1 ? 'es' : ''} at ${M.join(', ')}: ${S.join(' + ')} = ${v}${o ? ', the best so far' : ''}.`, A.arr('houses', h, { hl: Object.fromEntries(h.map((_, i) => [i, ['ok', 'alt', 'cur'][C.filter(c => c <= i).length % 3]])) }), A.vars({ best: b })); return; } if (S.length === k) return; for (let e = s; e < h.length; e++) { const m = h[(s + e) >> 1]; C.push(e + 1); g(e + 1, [...S, h.slice(s, e + 1).reduce((t, x) => t + Math.abs(x - m), 0)], [...M, m]); C.pop(); } }; g(0, [], []); A.step(`Smallest sum ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Three mailboxes', 'k = 3', () => run([1, 4, 8, 10, 20], 3));
""",
        ),
        dict(
            name='Groups of neighbouring houses',
            idea='Each mailbox serves a group of neighbours and stands best at their median.',
            approach=r"""
**Cost of a group.** Sort the houses. For the group `i … j`, the median is optimal, and the outer two houses together cost `h[j] - h[i]`, wherever the mailbox stands between them. So `cost[i][j] = cost[i+1][j-1] + h[j] - h[i]`.
**DP over groups.** `best[j]` is the smallest sum for the first `j` houses. With one more mailbox, try all beginnings `i` of the last group: `best[i] + cost[i][j-1]`.

* Time: **O(k · n²)** — plus O(n²) for the costs.
* Space: **O(n²)** — the costs.
""",
            code=r"""
class AllocateMailboxes {
public:
    int minDistance(const std::vector<int>& houses, int k) {
        int n = std::ssize(houses);
        std::vector<int> h = houses;
        std::sort(h.begin(), h.end());
        std::vector<std::vector<int>> cost(n, std::vector<int>(n));
        for (int i = n - 2; i >= 0; --i)
            for (int j = i + 1; j < n; ++j) cost[i][j] = h[j] - h[i] + (i + 1 < j ? cost[i + 1][j - 1] : 0);
        std::vector<int> best(n + 1);
        for (int j = 1; j <= n; ++j) best[j] = cost[0][j - 1];
        for (int boxes = 2; boxes <= k; ++boxes)
            for (int j = n; j > 0; --j)
                for (int i = 0; i < j; ++i) best[j] = std::min(best[j], best[i] + cost[i][j - 1]);
        return best[n];
    }
};
""",
            trace=r"""
function run(H, k) {
  const h = H.slice().sort((a, b) => a - b), n = h.length, C = h.map(() => new Array(n).fill(0)); for (let i = n - 2; i >= 0; i--) for (let j = i + 1; j < n; j++) C[i][j] = h[j] - h[i] + (i + 1 < j ? C[i + 1][j - 1] : 0); A.step('Sort the houses.', A.arr('houses', h)); A.step(`Cost of each group with one mailbox. Example: houses 0 to ${n - 1} cost ${C[0][n - 1]}.`, A.grid('cost from i to j', C.map((r, i) => r.map((x, j) => (j < i ? '' : x))), { hl: { [`0,${n - 1}`]: 'cur' } })); const B = [0, ...C[0]]; A.step('One mailbox for the first houses.', A.arr('best, 1 mailbox', B)); for (let p = 2; p <= k; p++) for (let j = n; j > 0; j--) { let w = -1; for (let i = 0; i < j; i++) if (B[i] + C[i][j - 1] < B[j]) { B[j] = B[i] + C[i][j - 1]; w = i; } A.step(w >= 0 ? `First ${j} houses: the last group begins at ${w}, ${B[w]} + ${C[w][j - 1]} = ${B[j]}.` : `First ${j} house${j > 1 ? 's' : ''}: ${B[j]} stays.`, A.arr('houses', h, w >= 0 ? { range: [w, j - 1] } : {}), A.arr(`best, ${p} mailboxes`, B, { hl: { [j]: 'ok', [w]: 'alt' } })); } A.step(`Smallest sum ${B[n]}.`, A.text('Result', B[n], 'ok'));
}
A.scenario('Three mailboxes', 'k = 3', () => run([1, 4, 8, 10, 20], 3));
A.scenario('Two mailboxes', 'k = 2', () => run([2, 3, 5, 12, 18], 2));
""",
        ),
    ],
)
