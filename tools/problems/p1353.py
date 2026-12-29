"""1353. Maximum Number of Events That Can Be Attended"""

PROBLEM = dict(
    num=1353,
    slug='maximum-number-of-events-that-can-be-attended',
    title='Maximum Number of Events That Can Be Attended',
    diff='Medium',
    topic='Heap',
    spec=r"""
`events[i] = [start, end]` can be attended on any single day from `start` to `end`. You can attend one event per day. Return the maximum number of events
you can attend.

**Example**
```
[[1,2],[2,3],[3,4]]       → 3
[[1,2],[2,3],[3,4],[1,2]] → 4
```

**Constraints**
* `1 <= events.length <= 10^5`, `1 <= start <= end <= 10^5`
""",
    test=r"""
static MaxEventsAttended solution;

TEST(examples) {
    expectEqual(3, solution.maxEvents({{1, 2}, {2, 3}, {3, 4}}));
    expectEqual(4, solution.maxEvents({{1, 2}, {2, 3}, {3, 4}, {1, 2}}));
    expectEqual(4, solution.maxEvents({{1, 4}, {4, 4}, {2, 2}, {3, 4}, {1, 1}}));
    expectEqual(1, solution.maxEvents({{5, 5}, {5, 5}}));
}
""",
    versions=[
        dict(
            name='Next free day with union–find',
            idea='Sort by end day and book the first free day at or after each start; a union–find skips over booked days.',
            approach=r"""
**Book the earliest free day.** Handle events in order of end day. `next[d]` leads to the first free day `>= d`. If that day is within the event, book it and link
it to the following day. Path compression keeps lookups short.

* Time: **O(n log n + D)** — sorting, plus near-constant lookups over `D` days.
* Space: **O(D)** — one link per day.
""",
            code=r"""
class MaxEventsAttended {
    std::vector<int> next;

public:
    int maxEvents(const std::vector<std::vector<int>>& events) {
        std::vector<std::vector<int>> e = events;
        std::stable_sort(e.begin(), e.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] < b[1]; });
        next = std::vector<int>(e.back()[1] + 2);
        for (int d = 0; d < std::ssize(next); ++d) next[d] = d;
        int attended = 0;
        for (const std::vector<int>& x : e) {
            int day = find(x[0]);
            if (day <= x[1]) {
                ++attended;
                next[day] = day + 1;
            }
        }
        return attended;
    }

private:
    int find(int d) {
        while (next[d] != d) d = next[d] = next[next[d]];
        return d;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(ev) {
  const e = ev.slice().sort((a, b) => a[1] - b[1]), D = e.at(-1)[1] + 2, nx = [...Array(D).keys()], f = d => { while (nx[d] !== d) d = nx[d]; return d; }, L = e.map(x => `${x[0]}–${x[1]}`), book = new Array(D).fill(''); let c = 0;
  A.step('Sort by end day. next[d] leads to the first free day from d on.', A.arr('events', L), A.arr('next', nx));
  e.forEach((x, i) => { const d = f(x[0]), ok = d <= x[1]; if (ok) { c++; nx[d] = d + 1; book[d] = L[i]; } A.step(`${L[i]}: the first free day from ${x[0]} is ${d}. ${ok ? 'Book it.' : 'Too late, skip.'}`, A.arr('events', L, { hl: { [i]: ok ? 'ok' : 'bad' } }), A.arr('day booked by', book, { hl: ok ? { [d]: 'ok' } : {} }), A.arr('next', nx)); });
  A.step(`${c} events attended.`, A.text('Result', c, 'ok'));
}
A.scenario('Everything fits', '4 events', () => run([[1, 2], [2, 3], [3, 4], [1, 2]]));
A.scenario('Tight schedule', 'one is missed', () => run([[1, 4], [4, 4], [2, 2], [3, 4], [1, 1]]));
""",
        ),
        dict(
            name='Day by day with a min-heap',
            idea='Each day, attend the open event that ends soonest.',
            approach=r"""
**Most urgent first.** Sort by start day. Move through the days with a heap of end days of the events already open. Each day: add the events that start, throw
away those that have ended, and attend the one with the earliest end. When the heap is empty, jump to the next start.

* Time: **O(n log n)** — sorting, plus one push and pop per event.
* Space: **O(n)** — the heap.
""",
            code=r"""
class MaxEventsAttended {
public:
    int maxEvents(const std::vector<std::vector<int>>& events) {
        std::vector<std::vector<int>> e = events;
        std::stable_sort(e.begin(), e.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        std::priority_queue<int, std::vector<int>, std::greater<>> ends;
        int attended = 0, i = 0, day = 0;
        while (i < std::ssize(e) || !ends.empty()) {
            if (ends.empty()) day = std::max(day, e[i][0]);
            while (i < std::ssize(e) && e[i][0] <= day) ends.push(e[i++][1]);
            while (!ends.empty() && ends.top() < day) ends.pop();
            if (!ends.empty()) {
                ends.pop();
                ++attended;
                ++day;
            }
        }
        return attended;
    }
};
""",
            trace=r"""
function run(ev) {
  const e = ev.slice().sort((a, b) => a[0] - b[0]), L = e.map(x => `${x[0]}–${x[1]}`); let h = [], i = 0, day = 0, c = 0; const hl = {};
  A.step('Sort the events by start day and go through the days.', A.arr('events', L));
  while (i < e.length || h.length) {
    if (!h.length) day = Math.max(day, e[i][0]); while (i < e.length && e[i][0] <= day) h.push(i++);
    const late = h.filter(k => e[k][1] < day); late.forEach(k => (hl[k] = 'bad')); h = h.filter(k => e[k][1] >= day).sort((a, b) => e[a][1] - e[b][1]);
    if (!h.length) { A.step(`Day ${day}: every open event has ended.`, A.arr('events', L, { hl })); continue; }
    const k = h.shift(); hl[k] = 'ok'; c++; A.step(`Day ${day}: ${late.length ? `${late.length} missed. ` : ''}Attend ${L[k]}, the open event that ends first.`, A.arr('events', L, { hl: { ...hl, [k]: 'cur' } }), A.arr('still open (end days)', h.map(x => e[x][1]), { noIdx: true }), A.vars({ attended: c })); day++;
  }
  A.step(`${c} of ${e.length} events attended.`, A.arr('events', L, { hl }), A.text('Result', c, 'ok'));
}
A.scenario('Everything fits', '4 events', () => run([[1, 2], [2, 3], [3, 4], [1, 2]]));
A.scenario('Tight schedule', 'one is missed', () => run([[1, 4], [4, 4], [2, 2], [3, 4], [1, 1]]));
""",
        ),
    ],
)
