"""3480. Maximize Subarrays After Removing One Conflicting Pair"""

PROBLEM = dict(
    num=3480,
    slug='maximize-subarrays-after-removing-one-conflicting-pair',
    title='Maximize Subarrays After Removing One Conflicting Pair',
    diff='Hard',
    topic='Enumeration',
    spec=r"""
The array contains `1 … n`. Remove exactly one of the conflicting pairs; then count the non-empty subarrays that do not contain both numbers of any remaining pair. Return the largest possible count.

**Example**
```
n = 4, [[2,3],[1,4]]       → 9
n = 5, [[1,2],[2,5],[3,5]] → 12
```

**Constraints**
* `2 <= n <= 10^5`, up to `2n` pairs
""",
    test=r"""
static RemoveConflictingPair solution;

TEST(examples) {
    expectEqual(9LL, solution.maxSubarrays(4, {{2, 3}, {1, 4}}));
    expectEqual(12LL, solution.maxSubarrays(5, {{1, 2}, {2, 5}, {3, 5}}));
    expectEqual(3LL, solution.maxSubarrays(2, {{2, 1}}));
}
""",
    versions=[
        dict(
            name='Remove each pair and count',
            idea='Count all valid subarrays for every choice.',
            approach=r"""
**Brute force.** Without the removed pair, one pass over all right ends with the largest left partner is enough.

* Time: **O(p · (n + p))** — one count per pair.
* Space: **O(n)** — the limit for each right end.
""",
            code=r"""
class RemoveConflictingPair {
public:
    long long maxSubarrays(int n, const std::vector<std::vector<int>>& conflictingPairs) {
        long long best = 0;
        for (const std::vector<int>& removed : conflictingPairs) {
            std::vector<int> limit(n + 1);
            for (const std::vector<int>& p : conflictingPairs) {
                if (p == removed) continue;
                int b = std::max(p[0], p[1]);
                limit[b] = std::max(limit[b], std::min(p[0], p[1]));
            }
            long long count = 0;
            for (int r = 1; r <= n; ++r) {
                limit[r] = std::max(limit[r], limit[r - 1]);
                count += r - limit[r];
            }
            best = std::max(best, count);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n, P) {
  let b = 0; const L = P.map(p => p.join('–')); A.step('Leave out one pair after the other.', A.arr('pairs', L, { noIdx: true })); P.forEach((x, i) => { const l = new Array(n + 1).fill(0); P.forEach((p, j) => { if (j !== i) l[Math.max(...p)] = Math.max(l[Math.max(...p)], Math.min(...p)); }); for (let r = 1; r <= n; r++) l[r] = Math.max(l[r], l[r - 1]); const C = [...Array(n).keys()].map(r => r + 1 - l[r + 1]), c = C.reduce((p, q) => p + q); A.step(`Without ${L[i]}: the start must be after these limits.`, A.arr('pairs', L, { noIdx: true, hl: { [i]: 'bad' } }), A.arr('limit for the ends 1, 2, …', l.slice(1), { noIdx: true })); b = Math.max(b, c); A.step(`${C.join(' + ')} = ${c} subarrays.`, A.arr('subarrays per end', C, { noIdx: true }), A.vars({ best: b })); }); A.step(`${b} subarrays.`, A.text('Result', b, 'ok'));
}
A.scenario('Two pairs', 'n = 4', () => run(4, [[2, 3], [1, 4]]));
""",
        ),
        dict(
            name='The two strongest limits',
            idea='For each right end, only the largest left partner limits the start; removing it gives the way to the second largest.',
            approach=r"""
**Gain per removed pair.** Order each pair as `a < b`. For a right end `r`, all pairs with `b <= r` matter; the start must be greater than the largest such `a`, called `first`. This gives `r - first` subarrays. If the pair with `first` is removed, the limit falls to `second`, so this pair gains `first - second` at this end. Add up the gains per left number; if two pairs share the same `a`, then `second = first` and nothing is gained.

* Time: **O(n + p)** — `p` pairs, each processed once.
* Space: **O(n + p)** — the partners by right number and the gains.
""",
            code=r"""
class RemoveConflictingPair {
public:
    long long maxSubarrays(int n, const std::vector<std::vector<int>>& conflictingPairs) {
        std::vector<std::vector<int>> partners(n + 1);
        for (const std::vector<int>& p : conflictingPairs)
            partners[std::max(p[0], p[1])].push_back(std::min(p[0], p[1]));
        long long total = 0, bestGain = 0;
        std::vector<long long> gain(n + 1);
        int first = 0, second = 0;
        for (int r = 1; r <= n; ++r) {
            for (int a : partners[r]) {
                if (a > first) {
                    second = first;
                    first = a;
                } else second = std::max(second, a);
            }
            total += r - first;
            gain[first] += first - second;
            bestGain = std::max(bestGain, gain[first]);
        }
        return total + bestGain;
    }
};
""",
            trace=r"""
function run(n, P) {
  const Q = P.map(p => [Math.min(...p), Math.max(...p)]); let f = 0, s = 0, t = 0; const G = {}; A.step('Conflicting pairs, smaller number first.', A.arr('numbers', [...Array(n).keys()].map(i => i + 1), { noIdx: true }), A.arr('pairs', Q.map(p => p.join('–')), { noIdx: true })); for (let r = 1; r <= n; r++) { const N = Q.filter(q => q[1] === r).map(q => q[0]); for (const a of N) { if (a > f) { s = f; f = a; } else s = Math.max(s, a); } t += r - f; if (f) G[f] = (G[f] || 0) + f - s; A.step(`End ${r}: ${f ? `the start must be after ${f}, without this pair after ${s}` : 'every start is allowed'}. ${r - f} subarray${r - f === 1 ? '' : 's'}${f ? `, gain ${f - s}` : ''}.`, A.arr('numbers', [...Array(n).keys()].map(i => i + 1), { noIdx: true, range: [f, r - 1], hl: { [r - 1]: 'cur', [f - 1]: 'bad', [s - 1]: 'alt' } }), A.map('gain by left number', G, { hl: f }), A.vars({ total: t })); } const g = Math.max(0, ...Object.values(G)); A.step(`${t} subarrays with all pairs, best gain ${g}.`, A.vars({ total: t, gain: g })); A.step(`${t + g} subarrays.`, A.text('Result', t + g, 'ok'));
}
A.scenario('Two pairs', 'n = 4', () => run(4, [[2, 3], [1, 4]]));
A.scenario('Three pairs', 'n = 5', () => run(5, [[1, 2], [2, 5], [3, 5]]));
""",
        ),
    ],
)
