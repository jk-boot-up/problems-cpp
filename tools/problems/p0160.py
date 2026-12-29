"""160. Intersection of Two Linked Lists"""

PROBLEM = dict(
    num=160,
    slug='intersection-of-two-linked-lists',
    title='Intersection of Two Linked Lists',
    diff='Easy',
    topic='Linked List',
    spec=r"""
Two singly linked lists may merge into a shared tail. Return the first shared **node**, or `null` if they do not intersect. Do not modify
the lists.

**Example**
```
A: 4 → 1 ↘
            8 → 4 → 5
B: 5 → 6 → 1 ↗          → the node with value 8
```

**Constraints**
* `1 <= m, n <= 3 * 10^4`

**Follow-up:** O(m + n) time and O(1) memory.
""",
    test=r"""
static IntersectionOfTwoLists solution;

TEST(shared) {
    ListNode* shared = ListNode::of({8, 4, 5});
    ListNode* a = new ListNode(4, new ListNode(1, shared));
    ListNode* b = new ListNode(5, new ListNode(6, new ListNode(1, shared)));
    expectTrue(shared == solution.getIntersectionNode(a, b));
}

TEST(disjoint) { expectTrue(solution.getIntersectionNode(ListNode::of({2, 6, 4}), ListNode::of({1, 5})) == nullptr); }
""",
    versions=[
        dict(
            name='Remember the nodes',
            idea='Store all nodes of one list and look up those of the other.',
            approach=r"""
**Hash set of nodes.** The set compares the nodes themselves, not their values, since equal values do not mean the same node. The first node of list B that is in the set is the intersection.

* Time: **O(m + n)** — each node is handled once.
* Space: **O(m)** — the nodes of list A.
""",
            code=r"""
class IntersectionOfTwoLists {
public:
    ListNode* getIntersectionNode(ListNode* headA, ListNode* headB) {
        MyHashSet<ListNode*> seen;
        for (ListNode* node = headA; node != nullptr; node = node->next) seen.insert(node);
        for (ListNode* node = headB; node != nullptr; node = node->next)
            if (seen.contains(node)) return node;
        return nullptr;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a, b, s) {
  const P = [...a, ...s], Q = [...b, ...s], m = P.length; const S = []; A.step('Store the nodes of list A.', A.list('list A', P), A.list('list B', Q)); P.forEach((x, i) => { S.push(`node ${x} (A${i})`); A.step(`Store the node ${x}.`, A.list('list A', P, { hl: { [i]: 'cur' } }), A.arr('set of nodes', S, { noIdx: true })); }); for (let j = 0; j < Q.length; j++) { const o = j >= b.length; A.step(o ? `The node ${Q[j]} is in the set.` : `The node ${Q[j]} is not in the set${P.includes(Q[j]) ? ', only another node with this value' : ''}.`, A.list('list B', Q, { hl: { [j]: o ? 'ok' : 'bad' } }), A.arr('set of nodes', S, { noIdx: true, hl: o ? { [a.length]: 'ok' } : {} })); if (o) { A.step(`Intersection at ${Q[j]}.`, A.text('Result', Q[j], 'ok')); return; } } A.step('No node is shared.', A.text('Result', 'null', 'bad'));
}
A.scenario('Common end', 'three shared nodes', () => run([4, 1], [5, 6, 1], [8, 4, 5]));
A.scenario('No common node', 'separate lists', () => run([2, 6, 4], [1, 5], []));
""",
        ),
        dict(
            name='Equal rests',
            idea='Skip the extra nodes of the longer list, then walk together.',
            approach=r"""
**Compare the lengths.** From the intersection on, both lists are equally long. If the longer list starts later by the difference, both pointers arrive there at the same time.

* Time: **O(m + n)** — two passes over each list.
* Space: **O(1)**
""",
            code=r"""
class IntersectionOfTwoLists {
public:
    ListNode* getIntersectionNode(ListNode* headA, ListNode* headB) {
        int extra = length(headA) - length(headB);
        for (; extra > 0; --extra) headA = headA->next;
        for (; extra < 0; ++extra) headB = headB->next;
        while (headA != headB) {
            headA = headA->next;
            headB = headB->next;
        }
        return headA;
    }

private:
    int length(ListNode* node) {
        int length = 0;
        for (; node != nullptr; node = node->next) ++length;
        return length;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a, b, s) {
  const P = [...a, ...s], Q = [...b, ...s], m = P.length, n = Q.length; let i = 0, j = 0; const V = c => [A.list('list A', P, { hl: { [i]: c } }), A.list('list B', Q, { hl: { [j]: c } })]; A.step('Count the nodes.', V('cur'), A.vars({ 'length A': m, 'length B': n })); while (m - i > n - j) { i++; A.step('List A is longer: move its pointer.', V('cur')); } while (n - j > m - i) { j++; A.step('List B is longer: move its pointer.', V('cur')); } A.step(`Both rests have ${m - i} nodes.`, V('sel')); while (i < m && m - i > s.length) { A.step(`${P[i]} and ${Q[j]} are different nodes${P[i] === Q[j] ? ', although the values are equal' : ''}.`, V('bad')); i++; j++; } if (i < m) { A.step(`Both pointers are at the same node ${P[i]}.`, V('ok')); A.step(`Intersection at ${P[i]}.`, A.text('Result', P[i], 'ok')); } else A.step('Both pointers have left the lists together: no intersection.', A.text('Result', 'null', 'bad'));
}
A.scenario('Common end', 'three shared nodes', () => run([4, 1], [5, 6, 1], [8, 4, 5]));
A.scenario('No common node', 'separate lists', () => run([2, 6, 4], [1, 5], []));
""",
        ),
        dict(
            name='Switching pointers',
            idea='Two pointers walk A then B and B then A; after equal total distances they meet at the intersection (or both reach null).',
            approach=r"""
**Equalize the distances.** `p` walks A then B; `q` walks B then A. Each travels `a + c + b` steps before reaching the intersection
(where `c` is the shared length), so they arrive together, or both reach `nullptr` if there is no intersection.

* Time: **O(m + n)** — each pointer walks both lists once.
* Space: **O(1)** — two pointers.
""",
            code=r"""
class IntersectionOfTwoLists {
public:
    ListNode* getIntersectionNode(ListNode* headA, ListNode* headB) {
        ListNode* p = headA;
        ListNode* q = headB;
        while (p != q) {
            p = p == nullptr ? headB : p->next;
            q = q == nullptr ? headA : q->next;
        }
        return p;
    }
};
""",
            trace=r"""
function run(aOnly, bOnly, shared) {
  const A1 = [...aOnly, ...shared], B1 = [...bOnly, ...shared];
  const pathP = [...A1.map((v, i) => ['A', i]), ['null', 0], ...B1.map((v, i) => ['B', i])], pathQ = [...B1.map((v, i) => ['B', i]), ['null', 0], ...A1.map((v, i) => ['A', i])];
  const same = (x, y) => { const sx = x[0] === 'A' ? x[1] - aOnly.length : x[0] === 'B' ? x[1] - bOnly.length : -9; const sy = y[0] === 'A' ? y[1] - aOnly.length : y[0] === 'B' ? y[1] - bOnly.length : -9; return sx >= 0 && sx === sy; };
  A.step(`List A has ${aOnly.length} nodes of its own, list B has ${bOnly.length}; they share ${shared.length}. p walks A then B; q walks B then A.`, A.list('A', A1, { hl: Object.fromEntries(shared.map((_, i) => [aOnly.length + i, 'alt'])) }), A.list('B', B1, { hl: Object.fromEntries(shared.map((_, i) => [bOnly.length + i, 'alt'])) }));
  for (let s = 0; s < pathP.length; s++) {
    const p = pathP[s], q = pathQ[s];
    const ptrA = [], ptrB = [];
    if (p[0] === 'A') ptrA.push([p[1], 'p']); if (p[0] === 'B') ptrB.push([p[1], 'p']);
    if (q[0] === 'A') ptrA.push([q[1], 'q']); if (q[0] === 'B') ptrB.push([q[1], 'q']);
    const meet = same(p, q);
    A.step(meet ? `p and q are on the same node, ${shared[p[0] === 'A' ? p[1] - aOnly.length : p[1] - bOnly.length]}: the intersection.` : `Step ${s}: ${p[0] === 'null' ? 'p reached the end and jumps to B' : 'p moves on'}; ${q[0] === 'null' ? 'q reached the end and jumps to A' : 'q moves on'}.`, A.list('A', A1, { ptr: ptrA }), A.list('B', B1, { ptr: ptrB }));
    if (meet) { A.step('Both pointers walked the same total distance, so they arrived together.', A.text('Result', 'node ' + shared[0], 'ok')); return; }
  }
}
A.scenario('Shared tail', 'A = 4→1→[8→4→5], B = 5→6→1→[8→4→5]', () => run([4, 1], [5, 6, 1], [8, 4, 5]));
""",
        ),
    ],
)
