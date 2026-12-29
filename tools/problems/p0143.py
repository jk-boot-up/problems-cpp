"""143. Reorder List"""

PROBLEM = dict(
    num=143,
    slug='reorder-list',
    title='Reorder List',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Reorder `L0 → L1 → … → Ln` into `L0 → Ln → L1 → Ln-1 → L2 → …` in place (re-link nodes, do not change values).

**Example**
```
1 → 2 → 3 → 4       becomes 1 → 4 → 2 → 3
1 → 2 → 3 → 4 → 5   becomes 1 → 5 → 2 → 4 → 3
```

**Constraints**
* `1 <= n <= 5 * 10^4`
""",
    test=r"""
static ReorderList solution;

static std::vector<int> reorder(const std::vector<int>& v) {
    ListNode* head = ListNode::of(v);
    solution.reorderList(head);
    return ListNode::toArray(head);
}

TEST(examples) {
    expectEqual({1, 4, 2, 3}, reorder({1, 2, 3, 4}));
    expectEqual({1, 5, 2, 4, 3}, reorder({1, 2, 3, 4, 5}));
    expectEqual({1}, reorder({1}));
}
""",
    versions=[
        dict(
            name='Nodes in an array',
            idea='Store all nodes and link them alternately from both ends.',
            approach=r"""
**Two pointers on an array.** With direct access to each node, take one from the front and one from the back in turn. The last node must point to nothing, or a circle arises.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the list of nodes.
""",
            code=r"""
class ReorderList {
public:
    void reorderList(ListNode* head) {
        std::vector<ListNode*> nodes;
        for (ListNode* node = head; node != nullptr; node = node->next) nodes.push_back(node);
        int i = 0, j = std::ssize(nodes) - 1;
        while (i < j) {
            nodes[i++]->next = nodes[j];
            if (i < j) nodes[j--]->next = nodes[i];
        }
        nodes[i]->next = nullptr;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(L) {
  let i = 0, j = L.length - 1; const O = [L[0]]; A.step('Store all nodes.', A.list('list', L)); const V = h => [A.arr('nodes', L, { hl: h }), A.list('linked so far', O)]; A.step(`Begin with ${L[0]}.`, V({ 0: 'ok' })); while (i < j) { O.push(L[j]); A.step(`${L[i]} points to ${L[j]} from the back.`, V({ [i]: 'cur', [j]: 'ok' })); i++; if (i < j) { O.push(L[i]); A.step(`${L[j]} points to ${L[i]} from the front.`, V({ [j]: 'cur', [i]: 'ok' })); j--; } } A.step(`${L[i]} is the end and points to nothing.`, V({ [i]: 'alt' })); A.step('Done.', A.list('Result', O));
}
A.scenario('Five nodes', '1→2→3→4→5', () => run([1, 2, 3, 4, 5]));
A.scenario('Four nodes', '1→2→3→4', () => run([1, 2, 3, 4]));
""",
        ),
        dict(
            name='Split, reverse, merge',
            idea='Split at the middle, reverse the second half, then weave the two halves together.',
            approach=r"""
**Three linear steps.** Find the middle with slow/fast pointers and cut the list there; reverse the second half; then alternately take one
node from each half.

* Time: **O(n)** — three passes.
* Space: **O(1)** — pointers only.
""",
            code=r"""
class ReorderList {
public:
    void reorderList(ListNode* head) {
        ListNode* slow = head;
        ListNode* fast = head;
        while (fast->next != nullptr && fast->next->next != nullptr) {
            slow = slow->next;
            fast = fast->next->next;
        }
        ListNode* second = nullptr;
        ListNode* cur = slow->next;
        slow->next = nullptr;
        while (cur != nullptr) {
            ListNode* next = cur->next;
            cur->next = second;
            second = cur;
            cur = next;
        }
        for (ListNode* first = head; second != nullptr;) {
            ListNode* n1 = first->next;
            ListNode* n2 = second->next;
            first->next = second;
            second->next = n1;
            first = n1;
            second = n2;
        }
    }
};
""",
            trace=r"""
function run(vals) {
  const mid = Math.ceil(vals.length / 2), first = vals.slice(0, mid), second = vals.slice(mid);
  A.step(`Find the middle with slow and fast pointers and cut the list into two halves.`, A.list('first half', first, { hl: first.map((_, i) => [i, 'sel']) }), A.list('second half', second, { hl: second.map((_, i) => [i, 'alt']) }));
  second.reverse();
  A.step('Reverse the second half.', A.list('first half', first), A.list('second half (reversed)', second, { hl: second.map((_, i) => [i, 'alt']) }));
  const out = [];
  for (let i = 0; i < first.length; i++) { out.push(first[i]); if (i < second.length) out.push(second[i]); A.step(`Take ${first[i]} from the first half${i < second.length ? `, then ${second[i]} from the second` : ''}.`, A.list('result', out, { hl: { [out.length - 1]: 'ok' } })); }
}
A.scenario('Five nodes', '1→2→3→4→5', () => run([1, 2, 3, 4, 5]));
""",
        ),
    ],
)
