"""141. Linked List Cycle"""

PROBLEM = dict(
    num=141,
    slug='linked-list-cycle',
    title='Linked List Cycle',
    diff='Easy',
    topic='Linked List',
    spec=r"""
Given the `head` of a linked list, return `true` if the list has a **cycle**: some node can be reached again by following `next`.

**Example 1**
```
Input:  3 → 2 → 0 → -4 → (back to 2)
Output: true
```

**Example 2**
```
Input:  1 → 2 → null
Output: false
```

**Constraints**
* `0 <= number of nodes <= 10^4`

**Follow-up:** O(1) memory.
""",
    test=r"""
static LinkedListCycle solution;

/** Builds a list whose tail points back to the node at index pos (pos = -1: no cycle). */
static ListNode* withCycle(int pos, const std::vector<int>& values) {
    std::vector<ListNode*> nodes(values.size());
    for (int i = 0; i < std::ssize(values); ++i) nodes[i] = new ListNode(values[i]);
    for (int i = 0; i + 1 < std::ssize(values); ++i) nodes[i]->next = nodes[i + 1];
    if (pos >= 0) nodes[std::ssize(values) - 1]->next = nodes[pos];
    return nodes[0];
}

TEST(cycle) { expectTrue(solution.hasCycle(withCycle(1, {3, 2, 0, -4}))); }

TEST(selfLoop) { expectTrue(solution.hasCycle(withCycle(0, {1}))); }

TEST(noCycle) {
    expectFalse(solution.hasCycle(ListNode::of({1, 2})));
    expectFalse(solution.hasCycle(nullptr));
}
""",
    versions=[
        dict(
            name='Visited-node set',
            idea='Remember every node visited; meeting one again means there is a cycle.',
            approach=r"""
**Hash set of nodes.** Walk the list and add each node (by identity) to a `MyHashSet`; if a node is already present, the list loops.

* Time: **O(n)** — each node is visited once.
* Space: **O(n)** — the set of visited nodes.
""",
            code=r"""
class LinkedListCycle {
public:
    bool hasCycle(ListNode* head) {
        MyHashSet<ListNode*> seen;
        for (ListNode* n = head; n != nullptr; n = n->next) {
            if (!seen.insert(n)) return true;
        }
        return false;
    }
};
""",
            trace=r"""
function run(vals, pos) {
  const n = vals.length, note = pos >= 0 ? `back to index ${pos} (${vals[pos]})` : 'null', seen = new Set();
  for (let i = 0, steps = 0; i >= 0 && steps < 2 * n + 1; steps++) {
    if (seen.has('node' + i)) { A.step(`Node ${vals[i]} was already visited, so there is a cycle.`, A.list('list', vals, { ptr: [[i, 'cur']], hl: { [i]: 'ok' }, note }), A.hashTable('visited nodes', seen, { hl: 'node' + i }), A.text('Result', 'true', 'ok')); return; }
    seen.add('node' + i);
    A.step(`Visit node ${vals[i]} and remember it.`, A.list('list', vals, { ptr: [[i, 'cur']], hl: [...seen].map(k => [+k.slice(4), 'sel']), note }), A.hashTable('visited nodes', seen, { hl: 'node' + i }));
    i = i + 1 < n ? i + 1 : pos;
  }
  A.step('We reached null, so there is no cycle.', A.text('Result', 'false', 'bad'));
}
A.scenario('Cycle', '3 → 2 → 0 → -4 → back to 2', () => run([3, 2, 0, -4], 1));
""",
        ),
        dict(
            name='Floyd fast and slow pointers',
            idea='A fast pointer (two steps) laps a slow pointer (one step) only if the list loops.',
            approach=r"""
**Floyd's tortoise and hare.** Move `slow` one step and `fast` two steps. If `fast` reaches `nullptr` there is no cycle. Inside a cycle,
the gap between them shrinks by one each step, so they must meet.

* Time: **O(n)** — fast enters the cycle within n steps and catches slow within one lap.
* Space: **O(1)** — two pointers.
""",
            code=r"""
class LinkedListCycle {
public:
    bool hasCycle(ListNode* head) {
        ListNode* slow = head;
        ListNode* fast = head;
        while (fast != nullptr && fast->next != nullptr) {
            slow = slow->next;
            fast = fast->next->next;
            if (slow == fast) return true;
        }
        return false;
    }
};
""",
            trace=r"""
function run(vals, pos) {
  const n = vals.length, next = i => (i + 1 < n ? i + 1 : pos >= 0 ? pos : -1);
  const note = pos >= 0 ? `back to index ${pos} (${vals[pos]})` : 'null';
  let slow = 0, fast = 0;
  A.step(`The last node points ${pos >= 0 ? 'back to index ' + pos : 'to null'}. slow moves 1 step, fast moves 2.`, A.list('list', vals, { ptr: [[0, 'slow'], [0, 'fast']], note }));
  while (true) {
    const f1 = next(fast), f2 = f1 < 0 ? -1 : next(f1);
    if (f1 < 0 || f2 < 0) { A.step('fast ran off the end of the list, so there is no cycle.', A.list('list', vals, { ptr: [[slow, 'slow']], note }), A.text('Result', 'false', 'bad')); return; }
    slow = next(slow); fast = f2;
    if (slow === fast) { A.step(`slow and fast meet at ${vals[slow]}. Only a loop lets fast catch up from behind, so there is a cycle.`, A.list('list', vals, { ptr: [[slow, 'slow'], [fast, 'fast']], hl: { [slow]: 'ok' }, note }), A.text('Result', 'true', 'ok')); return; }
    A.step(`slow moves to ${vals[slow]}; fast jumps to ${vals[fast]}.`, A.list('list', vals, { ptr: [[slow, 'slow'], [fast, 'fast']], hl: { [slow]: 'cur', [fast]: 'alt' }, note }));
  }
}
A.scenario('Cycle', '3 → 2 → 0 → -4 → back to 2', () => run([3, 2, 0, -4], 1));
A.scenario('No cycle', '1 → 2 → 3 → 4 → 5', () => run([1, 2, 3, 4, 5], -1));
""",
        ),
    ],
)
