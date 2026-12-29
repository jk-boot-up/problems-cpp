"""2054. Two Best Non-Overlapping Events"""

PROBLEM = dict(
    num=2054,
    slug='two-best-non-overlapping-events',
    title='Two Best Non-Overlapping Events',
    diff='Medium',
    topic='Heap',
    spec=r"""
`events[i] = [start, end, value]`, both ends included. Choose at most two events that do not overlap (the second starts after the first has ended) and return the largest sum of values.

**Example**
```
[[1,3,2],[4,5,2],[2,4,3]] → 4
[[1,3,2],[4,5,2],[1,5,5]] → 5
[[1,5,3],[1,5,1],[6,6,5]] → 8
```

**Constraints**
* `2 <= events.length <= 10^5`
""",
    test=r"""
static TwoBestEvents solution;

TEST(examples) {
    expectEqual(4, solution.maxTwoEvents({{1, 3, 2}, {4, 5, 2}, {2, 4, 3}}));
    expectEqual(5, solution.maxTwoEvents({{1, 3, 2}, {4, 5, 2}, {1, 5, 5}}));
    expectEqual(8, solution.maxTwoEvents({{1, 5, 3}, {1, 5, 1}, {6, 6, 5}}));
}
""",
    versions=[
        dict(
            name='All pairs',
            idea='Compare every event with every other.',
            approach=r"""
**Brute force.** Two events fit together if one starts after the other ends. Single events count as well.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class TwoBestEvents {
public:
    int maxTwoEvents(const std::vector<std::vector<int>>& events) {
        int best = 0;
        for (const std::vector<int>& a : events) {
            best = std::max(best, a[2]);
            for (const std::vector<int>& b : events)
                if (a[1] < b[0]) best = std::max(best, a[2] + b[2]);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(E) {
  let b = 0; const L = E.map(v => `${v[0]}–${v[1]}: ${v[2]}`); A.step('Try every event alone and with a later one.', A.arr('events', L, { noIdx: true })); E.forEach((x, i) => { b = Math.max(b, x[2]); const l = E.map((y, j) => j).filter(j => x[1] < E[j][0]), m = l.length ? Math.max(...l.map(j => E[j][2])) : 0; b = Math.max(b, x[2] + m); A.step(l.length ? `${L[i]}: the best later event adds ${m}, sum ${x[2] + m}.` : `${L[i]}: no later event.`, A.arr('events', L, { noIdx: true, hl: { ...Object.fromEntries(l.map(j => [j, 'ok'])), [i]: 'cur' } }), A.vars({ best: b })); }); A.step(`Largest sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two short events', '[1–3], [4–5], [2–4]', () => run([[1, 3, 2], [4, 5, 2], [2, 4, 3]]));
""",
        ),
        dict(
            name='Best finished event',
            idea='Go through the events by start; the best value among those already finished is the partner.',
            approach=r"""
**Two sorted orders.** Sort one copy by start and one by end. For each event by start, move the pointer in the second order over all events that ended before and keep their best value. The event together with this value is a candidate; 0 means attending only one.

* Time: **O(n log n)** — sorting; the scan is linear.
* Space: **O(n)** — the two copies.
""",
            code=r"""
class TwoBestEvents {
public:
    int maxTwoEvents(const std::vector<std::vector<int>>& events) {
        std::vector<std::vector<int>> byStart = events;
        std::vector<std::vector<int>> byEnd = events;
        std::stable_sort(byStart.begin(), byStart.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        std::stable_sort(byEnd.begin(), byEnd.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] < b[1]; });
        int best = 0, finished = 0, next = 0;
        for (const std::vector<int>& e : byStart) {
            while (byEnd[next][1] < e[0]) finished = std::max(finished, byEnd[next++][2]);
            best = std::max(best, finished + e[2]);
        }
        return best;
    }
};
""",
            trace=r"""
function run(E) {
  const s = E.slice().sort((a, b) => a[0] - b[0]), e = E.slice().sort((a, b) => a[1] - b[1]), L = x => x.map(v => `${v[0]}–${v[1]}: ${v[2]}`); let b = 0, f = 0, n = 0; A.step('Sort once by start and once by end.', A.arr('by start', L(s), { noIdx: true }), A.arr('by end', L(e), { noIdx: true })); s.forEach((x, i) => { const o = n; while (e[n][1] < x[0]) f = Math.max(f, e[n++][2]); b = Math.max(b, f + x[2]); A.step(`${n > o ? `${n - o} more event${n - o > 1 ? 's' : ''} ended before day ${x[0]}. ` : ''}${x[2]} + ${f} = ${x[2] + f}.`, A.arr('by start', L(s), { noIdx: true, hl: { [i]: 'cur' } }), A.arr('by end', L(e), { noIdx: true, hl: Object.fromEntries([...Array(n).keys()].map(k => [k, 'sel'])) }), A.vars({ 'best finished': f, best: b })); }); A.step(`Largest sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Two short events', '[1–3], [4–5], [2–4]', () => run([[1, 3, 2], [4, 5, 2], [2, 4, 3]]));
A.scenario('One long event wins', '[1–3], [4–5], [1–5]', () => run([[1, 3, 2], [4, 5, 2], [1, 5, 5]]));
""",
        ),
    ],
)
