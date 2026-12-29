"""502. IPO"""

PROBLEM = dict(
    num=502,
    slug='ipo',
    title='IPO',
    diff='Hard',
    topic='Heap',
    spec=r"""
You have initial capital `w` and may finish at most `k` distinct projects. Project `i` needs at least `capital[i]` to start and adds
`profits[i]` to your capital when finished. Return the maximum capital after at most `k` projects.

**Example**
```
Input:  k = 2, w = 0, profits = [1,2,3], capital = [0,1,1]
Output: 4   (do project 0 → w = 1, then project 2 → w = 4)
```

**Constraints**
* `1 <= k <= 10^5`; `0 <= w <= 10^9`; `1 <= n <= 10^5`
""",
    test=r"""
static IPO solution;

TEST(example1) { expectEqual(4, solution.findMaximizedCapital(2, 0, {1, 2, 3}, {0, 1, 1})); }

TEST(example2) { expectEqual(6, solution.findMaximizedCapital(3, 0, {1, 2, 3}, {0, 1, 2})); }

TEST(cannotStart) { expectEqual(0, solution.findMaximizedCapital(1, 0, {1, 2, 3}, {1, 1, 2})); }
""",
    versions=[
        dict(
            name='Search the best project each time',
            idea='Go through all projects for every round and take the best affordable one.',
            approach=r"""
**Direct greedy search.** The capital only grows, so taking the largest profit now is never wrong. Each round scans all projects again.

* Time: **O(n · k)** — one pass per round.
* Space: **O(n)** — marks for finished projects.
""",
            code=r"""
class IPO {
public:
    int findMaximizedCapital(int k, int w, const std::vector<int>& profits, const std::vector<int>& capital) {
        std::vector<bool> done(profits.size());
        for (int round = 0; round < k; ++round) {
            int best = -1;
            for (int i = 0; i < std::ssize(profits); ++i)
                if (!done[i] && capital[i] <= w && (best < 0 || profits[i] > profits[best])) best = i;
            if (best < 0) break;
            done[best] = true;
            w += profits[best];
        }
        return w;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(k, w, P, C) {
  const D = {}; const V = h => [A.arr('capital needed', C, { hl: { ...D, ...h } }), A.arr('profits', P, { hl: { ...D, ...h } }), A.vars({ capital: w })]; A.step(`At most ${k} projects.`, V({})); for (let r = 1; r <= k; r++) { const F = P.map((_, i) => i).filter(i => !D[i] && C[i] <= w); if (!F.length) { A.step(`Round ${r}: nothing is affordable.`, V({})); break; } const b = F.reduce((x, y) => (P[y] > P[x] ? y : x)); A.step(`Round ${r}: ${F.length} project${F.length > 1 ? 's are' : ' is'} affordable, the best profit is ${P[b]}.`, V({ ...Object.fromEntries(F.map(i => [i, 'sel'])), [b]: 'ok' })); w += P[b]; D[b] = 'bad'; A.step(`The capital grows to ${w}.`, V({})); } A.step(`${w}.`, A.text('Result', w, 'ok'));
}
A.scenario('Two projects', 'capital 0', () => run(2, 0, [1, 2, 3], [0, 1, 1]));
A.scenario('Larger projects open later', 'capital 1', () => run(3, 1, [2, 5, 3, 10], [0, 3, 1, 6]));
""",
        ),
        dict(
            name='Sort by capital + max-heap of profits',
            idea='Unlock every project you can afford, then always take the most profitable unlocked one.',
            approach=r"""
**Greedy with two structures.** Sort projects by required capital. Repeat `k` times: push the profits of every project whose capital
requirement is now within `w` into a max-heap; if the heap is empty, stop; otherwise add the largest profit to `w`.

* Time: **O(n log n)** — sorting plus heap operations (k ≤ n relevant pops).
* Space: **O(n)** — the sorted index and the heap.
""",
            code=r"""
class IPO {
public:
    int findMaximizedCapital(int k, int w, const std::vector<int>& profits, const std::vector<int>& capital) {
        int n = std::ssize(profits);
        std::vector<int> order(n);
        for (int i = 0; i < n; ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return capital[a] < capital[b]; });
        std::priority_queue<int> best;
        int next = 0;
        for (int round = 0; round < k; ++round) {
            while (next < n && capital[order[next]] <= w) best.push(profits[order[next++]]);
            if (best.empty()) break;
            w += best.top();
            best.pop();
        }
        return w;
    }
};
""",
            trace=r"""
function run(k, w, profits, capital) {
  const order = profits.map((_, i) => i).sort((a, b) => capital[a] - capital[b]), heap = []; let next = 0;
  const lab = order.map(i => `need ${capital[i]} → +${profits[i]}`);
  A.step(`Sort the projects by the capital they need. We start with ${w}.`, A.arr('projects by capital', lab), A.vars({ capital: w, roundsLeft: k }));
  for (let r = 0; r < k; r++) {
    while (next < order.length && capital[order[next]] <= w) heap.push(profits[order[next++]]);
    heap.sort((a, b) => b - a);
    if (!heap.length) { A.step(`No affordable project remains with capital ${w}. Stop.`, A.arr('projects by capital', lab, { hl: Object.fromEntries(order.map((_, t) => [t, t < next ? 'dim' : 'bad'])) }), A.vars({ capital: w })); break; }
    const p = heap.shift(); w += p;
    A.step(`Round ${r + 1}: every project needing at most ${w - p} is unlocked. The best unlocked profit is ${p}; take it. Capital is now ${w}.`, A.arr('projects by capital', lab, { hl: Object.fromEntries(order.map((_, t) => [t, t < next ? 'sel' : ''])) }), A.arr('max-heap of profits', heap), A.vars({ capital: w }));
  }
  A.step(`Final capital: ${w}.`, A.text('Result', w, 'ok'));
}
A.scenario('Classic', 'k = 2, w = 0, profits = [1,2,3], capital = [0,1,1]', () => run(2, 0, [1, 2, 3], [0, 1, 1]));
A.scenario('Unlock as you grow', 'k = 3, w = 1, profits = [2,5,3,10], capital = [0,3,1,6]', () => run(3, 1, [2, 5, 3, 10], [0, 3, 1, 6]));
""",
        ),
    ],
)
