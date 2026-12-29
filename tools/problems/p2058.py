"""2058. Find the Minimum and Maximum Number of Nodes Between Critical Points"""

PROBLEM = dict(
    num=2058,
    slug='find-the-minimum-and-maximum-number-of-nodes-between-critical-points',
    title='Find the Minimum and Maximum Number of Nodes Between Critical Points',
    diff='Medium',
    topic='Linked List',
    spec=r"""
A node is critical if it has both neighbours and is strictly larger or strictly smaller than both. Return `[smallest, largest]` distance between two critical points, or `[-1, -1]` if there are fewer than two.

**Example**
```
[3,1]               → [-1,-1]
[5,3,1,2,5,1,2]     → [1,3]
[1,3,2,2,3,2,2,2,7] → [3,3]
```

**Constraints**
* `2 <= nodes <= 10^5`
""",
    test=r"""
static CriticalPoints solution;

TEST(examples) {
    expectEqual({-1, -1}, solution.nodesBetweenCriticalPoints(ListNode::of({3, 1})));
    expectEqual({1, 3}, solution.nodesBetweenCriticalPoints(ListNode::of({5, 3, 1, 2, 5, 1, 2})));
    expectEqual({3, 3}, solution.nodesBetweenCriticalPoints(ListNode::of({1, 3, 2, 2, 3, 2, 2, 2, 7})));
    expectEqual({-1, -1}, solution.nodesBetweenCriticalPoints(ListNode::of({1, 3, 2})));
}
""",
    versions=[
        dict(
            name='Collect all positions',
            idea='Store the positions of all critical points and evaluate the list.',
            approach=r"""
**Two steps.** The positions are sorted by construction. The largest distance is last minus first; the smallest is found among neighbours.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the positions.
""",
            code=r"""
class CriticalPoints {
public:
    std::vector<int> nodesBetweenCriticalPoints(ListNode* head) {
        std::vector<int> points;
        int at = 1;
        for (ListNode* a = head; a->next->next != nullptr; a = a->next, ++at) {
            int x = a->val, y = a->next->val, z = a->next->next->val;
            if ((y > x && y > z) || (y < x && y < z)) points.push_back(at);
        }
        if (std::ssize(points) < 2) return {-1, -1};
        int smallest = INT_MAX;
        for (int i = 1; i < std::ssize(points); ++i) smallest = std::min(smallest, points[i] - points[i - 1]);
        return {smallest, points.back() - points.front()};
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const p = []; A.step('Collect the positions of the critical points.', A.list('list', a)); for (let i = 1; i + 1 < a.length; i++) { const c = (a[i] > a[i - 1] && a[i] > a[i + 1]) || (a[i] < a[i - 1] && a[i] < a[i + 1]); if (c) p.push(i); A.step(`${a[i - 1]}, ${a[i]}, ${a[i + 1]}: ${c ? 'critical' : 'not critical'}.`, A.list('list', a, { hl: { [i - 1]: 'sel', [i + 1]: 'sel', [i]: c ? 'ok' : 'cur' } }), A.arr('positions', p, { noIdx: true })); } if (p.length < 2) { A.step('Fewer than two critical points.', A.arr('Result', [-1, -1])); return; } const d = p.slice(1).map((x, i) => x - p[i]); A.step('Distances between neighbouring points.', A.arr('positions', p, { noIdx: true }), A.arr('distances', d, { noIdx: true })); A.step('Smallest distance, and last minus first.', A.arr('Result', [Math.min(...d), p.at(-1) - p[0]]));
}
A.scenario('Three critical points', '7 nodes', () => run([5, 3, 1, 2, 5, 1, 2]));
""",
        ),
        dict(
            name='First, last and previous point',
            idea='The largest distance is between the first and last critical point, the smallest one between neighbours.',
            approach=r"""
**One pass.** Walk with the previous value and a position counter. At each critical point, compare the distance to the previous one with the minimum; the maximum is the distance to the first one.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class CriticalPoints {
public:
    std::vector<int> nodesBetweenCriticalPoints(ListNode* head) {
        int first = 0, last = 0, smallest = INT_MAX;
        ListNode* node = head->next;
        for (int before = head->val, at = 1; node->next != nullptr; ++at) {
            int x = node->val, after = node->next->val;
            if (x > std::max(before, after) || x < std::min(before, after)) {
                if (first == 0) first = at;
                else smallest = std::min(smallest, at - last);
                last = at;
            }
            before = x;
            node = node->next;
        }
        return first == last ? std::vector<int>{-1, -1} : std::vector<int>{smallest, last - first};
    }
};
""",
            trace=r"""
function run(a) {
  let f = -1, l = -1, m = Infinity; const C = {}; A.step('Compare each inner node with both neighbours.', A.list('list', a)); for (let i = 1; i + 1 < a.length; i++) { const u = a[i] > a[i - 1] && a[i] > a[i + 1], d = a[i] < a[i - 1] && a[i] < a[i + 1]; let t = 'not critical'; if (u || d) { t = `a local ${u ? 'maximum' : 'minimum'}`; if (f < 0) f = i; else { m = Math.min(m, i - l); t += `, ${i - l} after the previous one`; } l = i; C[i] = 'ok'; } A.step(`Node ${i} with value ${a[i]}: ${t}.`, A.list('list', a, { hl: { ...C, [i]: u || d ? 'ok' : 'cur' } }), A.vars({ first: f < 0 ? '–' : f, last: l < 0 ? '–' : l, smallest: m === Infinity ? '–' : m })); } const r = f === l ? [-1, -1] : [m, l - f]; A.step(f === l ? 'Fewer than two critical points.' : `Smallest ${m}, largest ${l} − ${f} = ${l - f}.`, A.arr('Result', r));
}
A.scenario('Three critical points', '7 nodes', () => run([5, 3, 1, 2, 5, 1, 2]));
A.scenario('Equal neighbours', '9 nodes', () => run([1, 3, 2, 2, 3, 2, 2, 2, 7]));
""",
        ),
    ],
)
