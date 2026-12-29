"""237. Delete Node in a Linked List"""

PROBLEM = dict(
    num=237,
    slug='delete-node-in-a-linked-list',
    title='Delete Node in a Linked List',
    diff='Medium',
    topic='Linked List',
    spec=r"""
You are given only a reference to a node in a singly linked list (not the head). The node is not the tail and all values are unique.
Delete that node's value from the list: afterwards the list should read the same as before, minus that value.

**Example**
```
head = [4,5,1,9], node = 5 → [4,1,9]
head = [4,5,1,9], node = 1 → [4,5,9]
```

**Constraints**
* `2 <= n <= 1000`; the given node is not the last one
""",
    test=r"""
static DeleteNode solution;

TEST(examples) {
    ListNode* head = ListNode::of({4, 5, 1, 9});
    solution.deleteNode(head->next);
    expectEqual({4, 1, 9}, ListNode::toArray(head));
    ListNode* other = ListNode::of({4, 5, 1, 9});
    solution.deleteNode(other->next->next);
    expectEqual({4, 5, 9}, ListNode::toArray(other));
    ListNode* pair = ListNode::of({1, 2});
    solution.deleteNode(pair);
    expectEqual({2}, ListNode::toArray(pair));
}
""",
    versions=[
        dict(
            name='Move all following values',
            idea='Shift every later value one node forward and cut off the last node.',
            approach=r"""
**Like in an array.** The node before is unknown, so the node itself must take over the next value. Repeating this up to the end is correct, but unnecessary: after the first copy, the next node could simply be skipped.

* Time: **O(n)** — all nodes behind the given one.
* Space: **O(1)**
""",
            code=r"""
class DeleteNode {
public:
    void deleteNode(ListNode* node) {
        while (true) {
            node->val = node->next->val;
            if (node->next->next == nullptr) break;
            node = node->next;
        }
        node->next = nullptr;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(L, k) {
  L = L.slice(); A.step(`Delete ${L[k]}; the node before it is unknown.`, A.list('list', L, { hl: { [k]: 'bad' } })); let i = k; for (; i + 1 < L.length; i++) { L[i] = L[i + 1]; A.step(`Copy ${L[i]} one node forward.`, A.list('list', L, { hl: { [i]: 'ok', [i + 1]: 'cur' } })); } A.step('Cut off the last node.', A.list('list', L, { hl: { [i]: 'bad' } })); L.pop(); A.step('Done.', A.list('Result', L));
}
A.scenario('Near the front', 'delete 5', () => run([4, 5, 1, 9], 1));
A.scenario('Before the end', 'delete 1', () => run([4, 5, 1, 9], 2));
""",
        ),
        dict(
            name='Copy the next node',
            idea='You cannot reach the previous node, so become the next node instead: copy its value and skip it.',
            approach=r"""
**Steal the successor.** Copy `node->next->val` into `node`, then unlink `node->next`. The node that physically disappears is the successor,
but the sequence of values is exactly the list without the deleted value.

* Time: **O(1)** — two assignments, independent of the length.
* Space: **O(1)**.
""",
            code=r"""
class DeleteNode {
public:
    void deleteNode(ListNode* node) {
        node->val = node->next->val;
        node->next = node->next->next;
    }
};
""",
            trace=r"""
function run(vals, idx) {
  const a = vals.slice();
  A.step(`Delete ${a[idx]}. We only hold that node; the node before it is out of reach.`, A.list('list', a, { hl: { [idx]: 'cur' }, ptr: { [idx]: 'node' } }));
  A.step(`Copy the next value, ${a[idx + 1]}, into this node.`, A.list('list', a.map((v, i) => (i === idx ? a[idx + 1] : v)), { hl: { [idx]: 'ok', [idx + 1]: 'dim' }, ptr: { [idx]: 'node' } }));
  a[idx] = a[idx + 1];
  A.step(`Now two nodes hold ${a[idx]}. Point this node past its successor.`, A.list('list', a, { hl: { [idx + 1]: 'bad' }, ptr: { [idx]: 'node' } }));
  a.splice(idx + 1, 1);
  A.step(`The duplicate is gone. The list reads [${a}].`, A.list('list', a, { hl: { [idx]: 'ok' } }));
}
A.scenario('Middle node', '[4,5,1,9], delete 5', () => run([4, 5, 1, 9], 1));
A.scenario('Before the tail', '[4,5,1,9], delete 1', () => run([4, 5, 1, 9], 2));
""",
        ),
    ],
)
