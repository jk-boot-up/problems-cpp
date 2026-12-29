"""142. Linked List Cycle II"""

PROBLEM = dict(
    num=142,
    slug='linked-list-cycle-ii',
    title='Linked List Cycle II',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Return the node where the cycle in a linked list begins, or `null` if there is no cycle. Do not modify the list.

**Example**
```
3 → 2 → 0 → -4 → (back to 2)   → the node with value 2
1 → 2 → (back to 1)            → the node with value 1
```

**Constraints**
* `0 <= n <= 10^4`

**Follow-up:** O(1) memory.
""",
    test=r"""
static LinkedListCycleII solution;

static std::vector<ListNode*> build(int pos, const std::vector<int>& values) {
    std::vector<ListNode*> nodes(values.size());
    for (int i = 0; i < std::ssize(values); ++i) nodes[i] = new ListNode(values[i]);
    for (int i = 0; i + 1 < std::ssize(values); ++i) nodes[i]->next = nodes[i + 1];
    if (pos >= 0) nodes[std::ssize(values) - 1]->next = nodes[pos];
    return nodes;
}

TEST(cycle) {
    std::vector<ListNode*> n = build(1, {3, 2, 0, -4});
    expectTrue(n[1] == solution.detectCycle(n[0]));
    std::vector<ListNode*> m = build(0, {1, 2});
    expectTrue(m[0] == solution.detectCycle(m[0]));
}

TEST(noCycle) { expectTrue(solution.detectCycle(build(-1, {1, 2, 3})[0]) == nullptr); }
""",
    versions=[
        dict(
            name='Visited-node set',
            idea='The first node visited twice is the start of the cycle.',
            approach=r"""
**`MyHashSet` of nodes.** Walk the list; the first node already in the set is where the cycle begins.

* Time: **O(n)** — each node once.
* Space: **O(n)** — the set.
""",
            code=r"""
class LinkedListCycleII {
public:
    ListNode* detectCycle(ListNode* head) {
        MyHashSet<ListNode*> seen;
        for (ListNode* n = head; n != nullptr; n = n->next) {
            if (!seen.insert(n)) return n;
        }
        return nullptr;
    }
};
""",
            trace=r"""
function run(vals, pos) {
  const n = vals.length, seen = new Set();
  for (let i = 0; ; i = i + 1 < n ? i + 1 : pos) {
    if (seen.has(i)) { A.step(`Node ${vals[i]} is visited a second time: the cycle starts here.`, A.list('list', vals, { hl: { [i]: 'ok' }, note: `back to ${vals[pos]}` }), A.text('Result', vals[i], 'ok')); return; }
    seen.add(i);
    A.step(`Visit ${vals[i]}.`, A.list('list', vals, { hl: Object.fromEntries([...seen].map(k => [k, k === i ? 'cur' : 'sel'])), note: `back to ${vals[pos]}` }), A.hashTable('visited', new Set([...seen].map(k => 'node' + vals[k]))));
  }
}
A.scenario('Cycle at index 2', '1→2→3→4→5→6 → back to 3', () => run([1, 2, 3, 4, 5, 6], 2));
""",
        ),
        dict(
            name='Floyd: meet, then find the entrance',
            idea='After slow and fast meet, a pointer from the head and one from the meeting point reach the cycle start together.',
            approach=r"""
**Floyd's algorithm, phase 2.** Let `a` be the distance from the head to the cycle start. When slow and fast meet, slow has walked
`a + b`, fast `2(a + b)`, so `a + b` is a multiple of the cycle length. Walking `a` more steps from the meeting point therefore lands on
the cycle start, exactly when a pointer from the head gets there.

* Time: **O(n)** — two linear phases.
* Space: **O(1)** — two pointers.
""",
            code=r"""
class LinkedListCycleII {
public:
    ListNode* detectCycle(ListNode* head) {
        ListNode* slow = head;
        ListNode* fast = head;
        while (fast != nullptr && fast->next != nullptr) {
            slow = slow->next;
            fast = fast->next->next;
            if (slow == fast) {
                for (ListNode* p = head;; p = p->next, slow = slow->next) {
                    if (p == slow) return p;
                }
            }
        }
        return nullptr;
    }
};
""",
            trace=r"""
function run(vals, pos) {
  const n = vals.length, nx = i => (i + 1 < n ? i + 1 : pos), note = `back to ${vals[pos]}`;
  let slow = 0, fast = 0;
  do { slow = nx(slow); fast = nx(nx(fast)); A.step(`Phase 1: slow → ${vals[slow]}, fast → ${vals[fast]}.`, A.list('list', vals, { ptr: [[slow, 'slow'], [fast, 'fast']], note })); } while (slow !== fast);
  A.step(`They meet at ${vals[slow]}. Phase 2: start p at the head and move p and slow one step at a time.`, A.list('list', vals, { ptr: [[0, 'p'], [slow, 'slow']], hl: { [slow]: 'sel' }, note }));
  let p = 0;
  while (p !== slow) { p = nx(p); slow = nx(slow); A.step(`p → ${vals[p]}, slow → ${vals[slow]}.`, A.list('list', vals, { ptr: [[p, 'p'], [slow, 'slow']], note })); }
  A.step(`They meet at ${vals[p]}: the start of the cycle.`, A.list('list', vals, { hl: { [p]: 'ok' }, note }), A.text('Result', `node ${vals[p]} (index ${p})`, 'ok'));
}
A.scenario('Cycle at index 2', '1→2→3→4→5→6 → back to 3', () => run([1, 2, 3, 4, 5, 6], 2));
""",
        ),
    ],
)
