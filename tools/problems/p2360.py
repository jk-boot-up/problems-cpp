"""2360. Longest Cycle in a Graph"""

PROBLEM = dict(
    num=2360,
    slug='longest-cycle-in-a-graph',
    title='Longest Cycle in a Graph',
    diff='Hard',
    topic='Graph General',
    spec=r"""
In a directed graph each node has at most one outgoing edge: to `edges[i]`, or none if it is -1. Return the length of the longest cycle, or -1 if there is none.

**Example**
```
[3,3,4,2,3] → 3
[2,-1,3,1]  → -1
```

**Constraints**
* `2 <= n <= 10^5`, `edges[i] != i`
""",
    test=r"""
static LongestCycle solution;

TEST(examples) {
    expectEqual(3, solution.longestCycle({3, 3, 4, 2, 3}));
    expectEqual(-1, solution.longestCycle({2, -1, 3, 1}));
    expectEqual(4, solution.longestCycle({1, 0, 3, 4, 5, 2}));
}
""",
    versions=[
        dict(
            name='Peel off nodes without incoming edges',
            idea='Remove everything outside cycles first; what remains consists of cycles only.',
            approach=r"""
**Topological removal.** Nodes with no incoming edge cannot be on a cycle. Remove them, which may free others. Every remaining node has exactly one incoming and one outgoing edge, so the rest falls into separate cycles that are easy to count.

* Time: **O(n)** — each node is removed or counted once.
* Space: **O(n)** — in-degrees and marks.
""",
            code=r"""
class LongestCycle {
public:
    int longestCycle(const std::vector<int>& edges) {
        int n = std::ssize(edges), best = -1;
        std::vector<int> in(n);
        for (int to : edges)
            if (to >= 0) ++in[to];
        for (int i = 0; i < n; ++i) {
            for (int at = i; at >= 0 && in[at] == 0; at = edges[at]) {
                in[at] = -1;  // removed
                if (edges[at] < 0) break;
                --in[edges[at]];
            }
        }
        for (int i = 0; i < n; ++i) {
            int length = 0;
            for (int at = i; in[at] > 0; at = edges[at]) {
                in[at] = -1;
                ++length;
            }
            if (length > 0) best = std::max(best, length);
        }
        return best;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function circle(n) { return [...Array(n).keys()].map(i => ({ id: i, label: i, x: Math.round(190 + 130 * Math.sin(2 * Math.PI * i / n)), y: Math.round(150 - 110 * Math.cos(2 * Math.PI * i / n)) })); }
function run(e) {
  const n = e.length, N = circle(n), E = e.map((x, i) => [i, x]).filter(x => x[1] >= 0), d = e.map((_, i) => e.filter(x => x === i).length); const V = hl => [A.graph('graph', N, E, { directed: true, hl: { ...Object.fromEntries(d.map((x, i) => [i, x < 0 ? 'bad' : ''])), ...hl } }), A.arr('incoming edges', d.map(x => (x < 0 ? '–' : x)))]; A.step('Count the incoming edges.', V({})); let b = -1; for (let i = 0; i < n; i++) for (let a = i; a >= 0 && d[a] === 0; a = e[a]) { d[a] = -1; if (e[a] >= 0) d[e[a]]--; A.step(`Nothing leads to ${a}: remove it.`, V({ [a]: 'cur' })); if (e[a] < 0) break; } for (let i = 0; i < n; i++) { let c = 0; const hl = {}; for (let a = i; d[a] > 0; a = e[a]) { d[a] = -1; hl[a] = 'ok'; c++; } if (c) { b = Math.max(b, c); A.step(`A cycle with ${c} nodes remains.`, V(hl)); } } A.step(`Longest cycle: ${b}.`, A.text('Result', b, b > 0 ? 'ok' : 'bad'));
}
A.scenario('Two entry nodes', '[3,3,4,2,3]', () => run([3, 3, 4, 2, 3]));
A.scenario('No cycle', '[2,-1,3,1]', () => run([2, -1, 3, 1]));
""",
        ),
        dict(
            name='Time stamps',
            idea='Walk from every unvisited node; a node met again in the same walk closes a cycle.',
            approach=r"""
**Stamp each node once.** A global clock gives every visited node a time. Note the time at which a walk starts. If the walk reaches a stamped node, it was either stamped in this walk (time at or after its start), so a cycle has the length `clock - time`, or in an earlier walk, so there is nothing new.

* Time: **O(n)** — each node is stamped once.
* Space: **O(n)** — the time stamps.
""",
            code=r"""
class LongestCycle {
public:
    int longestCycle(const std::vector<int>& edges) {
        std::vector<int> time(edges.size());
        int clock = 1, best = -1;
        for (int i = 0; i < std::ssize(edges); ++i) {
            int start = clock, at = i;
            while (at != -1 && time[at] == 0) {
                time[at] = clock++;
                at = edges[at];
            }
            if (at != -1 && time[at] >= start) best = std::max(best, clock - time[at]);
        }
        return best;
    }
};
""",
            trace=r"""
function circle(n) { return [...Array(n).keys()].map(i => ({ id: i, label: i, x: Math.round(190 + 130 * Math.sin(2 * Math.PI * i / n)), y: Math.round(150 - 110 * Math.cos(2 * Math.PI * i / n)) })); }
function run(e) {
  const n = e.length, N = circle(n), E = e.map((x, i) => [i, x]).filter(x => x[1] >= 0), t = e.map(() => 0); let k = 1, b = -1; const V = hl => [A.graph('graph', N, E, { directed: true, hl: { ...Object.fromEntries(t.map((x, i) => [i, x ? 'sel' : ''])), ...hl } }), A.arr('time stamps', t.map(x => x || ''))]; A.step('Walk from each node and stamp the time.', V({})); for (let i = 0; i < n; i++) { if (t[i]) continue; const s = k; let a = i; while (a !== -1 && !t[a]) { t[a] = k++; A.step(`Node ${a} gets time ${t[a]}.`, V({ [a]: 'cur' })); a = e[a]; } if (a === -1) A.step('The walk ends: no cycle.', V({})); else if (t[a] >= s) { b = Math.max(b, k - t[a]); const hl = {}; let x = a; do { hl[x] = 'ok'; x = e[x]; } while (x !== a); A.step(`Node ${a} again, from this walk: a cycle of ${k} − ${t[a]} = ${k - t[a]} nodes.`, V(hl)); } else A.step(`Node ${a} belongs to an earlier walk: nothing new.`, V({ [a]: 'alt' })); } A.step(`Longest cycle: ${b}.`, A.text('Result', b, b > 0 ? 'ok' : 'bad'));
}
A.scenario('Two walks', '[3,3,4,2,3]', () => run([3, 3, 4, 2, 3]));
A.scenario('Two cycles', '[1,0,3,4,2,3]', () => run([1, 0, 3, 4, 2, 3]));
""",
        ),
    ],
)
