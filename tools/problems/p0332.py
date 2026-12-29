"""332. Reconstruct Itinerary"""

PROBLEM = dict(
    num=332,
    slug='reconstruct-itinerary',
    title='Reconstruct Itinerary',
    diff='Hard',
    topic='Graph General',
    spec=r"""
Given airline `tickets[i] = [from, to]`, use **all** tickets exactly once to build an itinerary starting at `"JFK"`. If several are valid,
return the lexicographically smallest. At least one valid itinerary exists.

**Example**
```
[["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]] → ["JFK","MUC","LHR","SFO","SJC"]
[["JFK","SFO"],["JFK","ATL"],["SFO","ATL"],["ATL","JFK"],["ATL","SFO"]] → ["JFK","ATL","JFK","SFO","ATL","SFO"]
```

**Constraints**
* `1 <= tickets.length <= 300`
""",
    test=r"""
static ReconstructItinerary solution;

TEST(examples) {
    expectEqual({"JFK", "MUC", "LHR", "SFO", "SJC"},
                solution.findItinerary({{"MUC", "LHR"}, {"JFK", "MUC"}, {"SFO", "SJC"}, {"LHR", "SFO"}}));
    expectEqual(
        {"JFK", "ATL", "JFK", "SFO", "ATL", "SFO"},
        solution.findItinerary({{"JFK", "SFO"}, {"JFK", "ATL"}, {"SFO", "ATL"}, {"ATL", "JFK"}, {"ATL", "SFO"}}));
}

TEST(deadEndFirst) {
    expectEqual({"JFK", "NRT", "JFK", "KUL"}, solution.findItinerary({{"JFK", "KUL"}, {"JFK", "NRT"}, {"NRT", "JFK"}}));
}
""",
    versions=[
        dict(
            name='Try the tickets in order',
            idea='Always take the smallest unused destination and go back when stuck.',
            approach=r"""
**Backtracking.** Sort the tickets by destination. From the current airport, try every unused ticket in this order. The first way that uses all tickets is the smallest one. In a dead end, give the last ticket back.

* Time: **O(d^E)** — `d` is the largest number of tickets from one airport; in the worst case, all ways are tried.
* Space: **O(E)** — sorted tickets, marks and the way.
""",
            code=r"""
class ReconstructItinerary {
public:
    std::vector<std::string> findItinerary(const std::vector<std::vector<std::string>>& tickets) {
        std::vector<std::vector<std::string>> sorted = tickets;
        std::stable_sort(
            sorted.begin(), sorted.end(),
            [](const std::vector<std::string>& a, const std::vector<std::string>& b) { return a[1] < b[1]; });
        std::vector<std::string> way = {"JFK"};
        std::vector<bool> used(sorted.size());
        travel(sorted, used, way);
        return way;
    }

private:
    bool travel(const std::vector<std::vector<std::string>>& tickets, std::vector<bool>& used,
                std::vector<std::string>& way) {
        if (std::ssize(way) == std::ssize(tickets) + 1) return true;
        std::string here = way.back();
        for (int i = 0; i < std::ssize(used); ++i) {
            if (used[i] || tickets[i][0] != here) continue;
            used[i] = true;
            way.push_back(tickets[i][1]);
            if (travel(tickets, used, way)) return true;
            way.pop_back();
            used[i] = false;
        }
        return false;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(T) {
  T = T.slice().sort((a, b) => (a[1] < b[1] ? -1 : a[1] > b[1] ? 1 : 0)); const W = ['JFK'], U = {}; const V = h => [A.arr('tickets by destination', T.map(t => t.join('→')), { hl: { ...Object.fromEntries(Object.keys(U).map(k => [k, 'sel'])), ...h } }), A.arr('way', W, { noIdx: true })]; A.step('Sort the tickets by destination.', V({})); const f = () => { if (W.length === T.length + 1) return true; const c = W.at(-1); let any = false; for (let i = 0; i < T.length; i++) { if (U[i] || T[i][0] !== c) continue; any = true; U[i] = 1; W.push(T[i][1]); A.step(`Fly ${T[i].join(' to ')}.`, V({ [i]: 'ok' })); if (f()) return true; W.pop(); delete U[i]; A.step(`Give the ticket to ${T[i][1]} back.`, V({ [i]: 'bad' })); } if (!any) A.step(`${c} is a dead end, ${T.length - Object.keys(U).length} ticket${T.length - Object.keys(U).length > 1 ? 's are' : ' is'} unused.`, V({})); return false; }; f(); A.step('All tickets are used.', A.arr('Result', W, { noIdx: true }));
}
A.scenario('Dead end first', 'JFK→KUL, JFK→NRT, NRT→JFK', () => run([['JFK', 'KUL'], ['JFK', 'NRT'], ['NRT', 'JFK']]));
A.scenario('Without going back', 'five tickets', () => run([['JFK', 'SFO'], ['JFK', 'ATL'], ['SFO', 'ATL'], ['ATL', 'JFK'], ['ATL', 'SFO']]));
""",
        ),
        dict(
            name='Hierholzer with sorted destinations',
            idea="Hierholzer's algorithm: take the smallest unused ticket each time; airports are added when they run out of tickets, giving the route in reverse.",
            approach=r"""
**Eulerian path.** Map each airport to a min-heap of destinations (a `MyHashMap` of priority queues). With an explicit stack,
keep flying the smallest unused ticket from the top airport; when an airport has no tickets left, pop it onto the front of the answer.
Dead ends are therefore placed last, which is why the greedy choice still uses every ticket.

* Time: **O(E log E)** — each ticket is pushed and popped from a heap once.
* Space: **O(E)** — the graph and the stack.
""",
            code=r"""
class ReconstructItinerary {
    using MinHeap = std::priority_queue<std::string, std::vector<std::string>, std::greater<>>;

public:
    std::vector<std::string> findItinerary(const std::vector<std::vector<std::string>>& tickets) {
        MyHashMap<std::string, MinHeap> graph;
        for (const std::vector<std::string>& t : tickets) graph[t[0]].push(t[1]);
        std::vector<std::string> route;
        std::stack<std::string> stack;
        stack.push("JFK");
        while (!stack.empty()) {
            MinHeap& next = graph[stack.top()];
            if (!next.empty()) {
                stack.push(next.top());
                next.pop();
            } else {
                route.push_back(stack.top());
                stack.pop();
            }
        }
        std::reverse(route.begin(), route.end());
        return route;
    }
};
""",
            trace=r"""
function run(tickets) {
  const g = {}; tickets.forEach(([a, b]) => (g[a] = g[a] || []).push(b)); Object.values(g).forEach(l => l.sort());
  const airports = [...new Set(tickets.flat())], nodes = airports.map(a => ({ id: a, label: a }));
  const used = []; const stack = ['JFK'], route = [];
  A.step('Always fly the alphabetically smallest unused ticket. When an airport has no tickets left, it goes to the front of the route.', A.graph('tickets', nodes, tickets.map(([a, b]) => [a, b]), { directed: true, hl: { JFK: 'cur' } }), A.stack('stack', stack));
  while (stack.length) {
    const top = stack[stack.length - 1];
    if (g[top] && g[top].length) { const nx = g[top].shift(); used.push([top, nx]); stack.push(nx); A.step(`From ${top}, fly to ${nx}.`, A.graph('tickets', nodes, tickets.map(([a, b]) => [a, b, '', used.some(([x, y]) => x === a && y === b) ? 'ok' : '']), { directed: true, hl: { [nx]: 'cur' } }), A.stack('stack', stack), A.arr('route', route)); }
    else { route.unshift(stack.pop()); A.step(`${top} has no tickets left: put it at the front of the route.`, A.stack('stack', stack), A.arr('route', route, { hl: { 0: 'ok' } })); }
  }
  A.step(`Itinerary: ${route.join(' → ')}.`, A.text('Result', route.join(' → '), 'ok'));
}
A.scenario('Dead end first', 'JFK→KUL, JFK→NRT, NRT→JFK', () => run([['JFK', 'KUL'], ['JFK', 'NRT'], ['NRT', 'JFK']]));
""",
        ),
    ],
)
