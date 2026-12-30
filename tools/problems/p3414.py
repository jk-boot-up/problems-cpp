"""3414. Maximum Score of Non-overlapping Intervals"""

PROBLEM = dict(
    num=3414,
    slug='maximum-score-of-non-overlapping-intervals',
    title='Maximum Score of Non-overlapping Intervals',
    diff='Hard',
    topic='Dynamic Programming',
    spec=r"""
Each interval is `[left, right, weight]`. Choose at most 4 intervals that do not share any point, with the largest total weight. Return their indices as the lexicographically smallest sorted array.

**Example**
```
[[1,3,2],[4,5,2],[1,5,5],[6,9,3],[6,7,1],[8,9,1]] → [2,3]
```

**Constraints**
* up to `5 * 10^4` intervals
""",
    test=r"""
static FourIntervals solution;

static std::vector<int> choose(const std::vector<std::vector<int>>& intervals) {
    std::vector<std::vector<int>> in;
    for (const std::vector<int>& x : intervals) in.push_back({x[0], x[1], x[2]});
    return solution.maximumWeight(in);
}

TEST(examples) {
    expectEqual({2, 3}, choose({{1, 3, 2}, {4, 5, 2}, {1, 5, 5}, {6, 9, 3}, {6, 7, 1}, {8, 9, 1}}));
    expectEqual({1, 3, 5, 6}, choose({{5, 8, 1}, {6, 7, 7}, {4, 7, 3}, {9, 10, 6}, {7, 8, 2}, {11, 14, 3}, {3, 5, 5}}));
    expectEqual({0}, choose({{1, 5, 4}, {5, 9, 4}}));
}
""",
    versions=[
        dict(
            name='Try all choices',
            idea='Go through all sets of at most four compatible intervals.',
            approach=r"""
**Backtracking in index order.** Indices are chosen in rising order, so sets appear in lexicographic order. Only a strictly larger weight replaces the best one, so ties keep the smaller array.

* Time: **O(n⁴)** — all sets of up to four intervals.
* Space: **O(1)** — at most four indices on the way.
""",
            code=r"""
class FourIntervals {
    long long bestWeight = 0;
    std::vector<int> best;

public:
    std::vector<int> maximumWeight(const std::vector<std::vector<int>>& intervals) {
        bestWeight = 0;
        best = {};
        std::vector<int> picks;
        choose(intervals, 0, picks, 0);
        return best;
    }

private:
    void choose(const std::vector<std::vector<int>>& intervals, int from, std::vector<int>& picks, long long weight) {
        if (weight > bestWeight) {
            bestWeight = weight;
            best = picks;
        }
        if (std::ssize(picks) == 4) return;
        for (int i = from; i < std::ssize(intervals); ++i) {
            const std::vector<int>& next = intervals[i];
            bool free = true;
            for (int p : picks) free &= intervals[p][1] < next[0] || next[1] < intervals[p][0];
            if (!free) continue;
            picks.push_back(i);
            choose(intervals, i + 1, picks, weight + next[2]);
            picks.pop_back();
        }
    }
};
""",
            tc='exp',
            sc='1',
            trace=r"""
function run(I) {
  let b = 0, r = []; const L = I.map(x => `${x[0]}–${x[1]}: ${x[2]}`), P = []; A.step('Choose indices in rising order.', A.arr('from–to: weight', L)); const f = (k, w) => { if (P.length) { const n = w > b; if (n) { b = w; r = P.slice(); } A.step(`Indices ${P.join(', ')}: weight ${w}${n ? ', the best so far' : ''}.`, A.arr('from–to: weight', L, { hl: Object.fromEntries(P.map(p => [p, n ? 'ok' : 'cur'])) }), A.vars({ best: b })); } if (P.length === 4) return; for (let i = k; i < I.length; i++) { if (!P.every(p => I[p][1] < I[i][0] || I[i][1] < I[p][0])) continue; P.push(i); f(i + 1, w + I[i][2]); P.pop(); } }; f(0, 0); A.step(`Weight ${b}.`, A.arr('Result', r, { noIdx: true }));
}
A.scenario('Two intervals are best', '6 intervals', () => run([[1, 3, 2], [4, 5, 2], [1, 5, 5], [6, 9, 3], [6, 7, 1], [8, 9, 1]]));
""",
        ),
        dict(
            name='Best choice for each number of intervals',
            idea='Sort by the end; each interval is skipped or added to the best choice that ends before it starts.',
            approach=r"""
**Weighted interval scheduling.** `best[c][i]` is the best choice of up to `c` intervals among the first `i`, sorted by right end. Taking interval `i` allows only intervals that end before its left end; binary search finds how many these are. A choice stores its weight and sorted indices, so ties are decided by comparing the index arrays. A better partial choice stays better after adding the same index, so this is safe.

* Time: **O(n log n)** — sorting and one search per interval; four layers of constant size.
* Space: **O(n)** — four choices per interval.
""",
            code=r"""
class FourIntervals {
    struct Choice {
        long long weight = 0;
        std::vector<int> picks;  // sorted indices

        Choice add(int index, int w) const {
            Choice more{weight + w, picks};
            more.picks.insert(std::lower_bound(more.picks.begin(), more.picks.end(), index), index);
            return more;
        }

        bool beats(const Choice& o) const { return weight != o.weight ? weight > o.weight : picks < o.picks; }
    };

public:
    std::vector<int> maximumWeight(const std::vector<std::vector<int>>& intervals) {
        int n = std::ssize(intervals);
        std::vector<int> order(n);
        std::iota(order.begin(), order.end(), 0);
        std::sort(order.begin(), order.end(), [&](int a, int b) { return intervals[a][1] < intervals[b][1]; });
        std::vector<std::vector<Choice>> best(5, std::vector<Choice>(n + 1));
        for (int i = 0; i < n; ++i) {
            const std::vector<int>& interval = intervals[order[i]];
            int lo = 0, hi = i;  // number of intervals that end before this one starts
            while (lo < hi) {
                int mid = std::midpoint(lo, hi);
                if (intervals[order[mid]][1] < interval[0]) lo = mid + 1;
                else hi = mid;
            }
            for (int c = 1; c <= 4; ++c) {
                Choice take = best[c - 1][lo].add(order[i], interval[2]);
                best[c][i + 1] = take.beats(best[c][i]) ? take : best[c][i];
            }
        }
        return best[4][n].picks;
    }
};
""",
            trace=r"""
function run(I) {
  const n = I.length, O = I.map((_, i) => i).sort((a, b) => I[a][1] - I[b][1]), L = O.map(i => `${I[i][0]}–${I[i][1]}: ${I[i][2]}`), B = [...Array(5)].map(() => [...Array(n + 1)].map(() => [0, []])); const c = (x, y) => { if (x[0] !== y[0]) return x[0] > y[0]; for (let i = 0; ; i++) { if (i === x[1].length) return i < y[1].length; if (i === y[1].length) return false; if (x[1][i] !== y[1][i]) return x[1][i] < y[1][i]; } }; const S = u => [1, 2, 3, 4].map(k => B[k].map((x, i) => (i > u ? '' : x[0]))); A.step('Sort the intervals by their right end.', A.arr('from–to: weight', L, { noIdx: true }), A.arr('index', O, { noIdx: true })); O.forEach((p, i) => { const q = O.filter((o, j) => j < i && I[o][1] < I[p][0]).length, h = {}; for (let k = 1; k <= 4; k++) { const t = [B[k - 1][q][0] + I[p][2], [...B[k - 1][q][1], p].sort((a, b) => a - b)]; const w = c(t, B[k][i]); B[k][i + 1] = w ? t : B[k][i]; h[`${k - 1},${i + 1}`] = w ? 'ok' : 'sel'; } A.step(`Interval ${p}: ${q} earlier interval${q === 1 ? '' : 's'} can stand before it. Best choice so far: ${B[4][i + 1][1].join(', ')}.`, A.arr('from–to: weight', L, { noIdx: true, hl: { ...Object.fromEntries([...Array(q).keys()].map(j => [j, 'ok'])), [i]: 'cur' } }), A.grid('weight with up to 1, 2, 3, 4 intervals', S(i + 1), { hl: h })); }); const r = B[4][n]; A.step(`Weight ${r[0]}.`, A.arr('from–to: weight', L, { noIdx: true, hl: Object.fromEntries(O.flatMap((p, i) => (r[1].includes(p) ? [[i, 'ok']] : []))) })); A.step('Chosen indices.', A.arr('Result', r[1], { noIdx: true }));
}
A.scenario('Two intervals are best', '6 intervals', () => run([[1, 3, 2], [4, 5, 2], [1, 5, 5], [6, 9, 3], [6, 7, 1], [8, 9, 1]]));
A.scenario('Four intervals are best', '7 intervals', () => run([[5, 8, 1], [6, 7, 7], [4, 7, 3], [9, 10, 6], [7, 8, 2], [11, 14, 3], [3, 5, 5]]));
""",
        ),
    ],
)
