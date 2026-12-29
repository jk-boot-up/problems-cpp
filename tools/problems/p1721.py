"""1721. Swapping Nodes in a Linked List"""

PROBLEM = dict(
    num=1721,
    slug='swapping-nodes-in-a-linked-list',
    title='Swapping Nodes in a Linked List',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Swap the **values** of the `k`-th node from the beginning and the `k`-th node from the end (1-indexed) and return the head.

**Example**
```
head = [1,2,3,4,5], k = 2 → [1,4,3,2,5]
head = [7,9,6,6,7,8,3,0,9,5], k = 5 → [7,9,6,6,8,7,3,0,9,5]
```

**Constraints**
* `1 <= k <= n <= 10^5`
""",
    test=r"""
static SwapNodesInList solution;

TEST(examples) {
    expectEqual({1, 4, 3, 2, 5}, ListNode::toArray(solution.swapNodes(ListNode::of({1, 2, 3, 4, 5}), 2)));
    expectEqual({7, 9, 6, 6, 8, 7, 3, 0, 9, 5},
                ListNode::toArray(solution.swapNodes(ListNode::of({7, 9, 6, 6, 7, 8, 3, 0, 9, 5}), 5)));
    expectEqual({1}, ListNode::toArray(solution.swapNodes(ListNode::of({1}), 1)));
    expectEqual({2, 1}, ListNode::toArray(solution.swapNodes(ListNode::of({1, 2}), 1)));
    expectEqual({1, 2, 3}, ListNode::toArray(solution.swapNodes(ListNode::of({1, 2, 3}), 2)));
}
""",
    versions=[
        dict(
            name='Nodes in an array',
            idea='Store all nodes, so that both can be reached by index.',
            approach=r"""
**Direct access.** The node at `k` from the front has the index `k - 1`, the one from the end `n - k`.

* Time: **O(n)** — one walk.
* Space: **O(n)** — references to all nodes.
""",
            code=r"""
class SwapNodesInList {
public:
    ListNode* swapNodes(ListNode* head, int k) {
        std::vector<ListNode*> nodes;
        for (ListNode* node = head; node != nullptr; node = node->next) nodes.push_back(node);
        ListNode* a = nodes[k - 1];
        ListNode* b = nodes[std::ssize(nodes) - k];
        int value = a->val;
        a->val = b->val;
        b->val = value;
        return head;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(L, k) {
  const n = L.length, i = k - 1, j = n - k; A.step('Put all nodes into an array.', A.list('list', L), A.arr('nodes', L)); A.step(`Number ${k} from the front: index ${i}.`, A.arr('nodes', L, { hl: { [i]: 'cur' } })); A.step(`Number ${k} from the end: index ${n} - ${k} = ${j}.`, A.arr('nodes', L, { hl: { [i]: 'cur', [j]: 'alt' } })); const M = L.slice(); [M[i], M[j]] = [M[j], M[i]]; A.step(`Swap ${L[i]} and ${L[j]}.`, A.list('Result', M, { hl: { [i]: 'ok', [j]: 'ok' } }));
}
A.scenario('Second node', '1→2→3→4→5, k = 2', () => run([1, 2, 3, 4, 5], 2));
A.scenario('Neighbours', '1→2→3→4, k = 2', () => run([1, 2, 3, 4], 2));
""",
        ),
        dict(
            name='Two pointers, swap values',
            idea='Walk k − 1 steps to find the k-th node; a second pointer started at the head reaches the k-th from the end when the first one falls off.',
            approach=r"""
**Gap of k.** Move `fast` to the `k`-th node and remember it as `first`. Then move `fast` and `slow` (from the head) together until `fast`
is the last node; `slow` is now the `k`-th from the end. Swap the two values.

* Time: **O(n)** — one pass.
* Space: **O(1)**.
""",
            code=r"""
class SwapNodesInList {
public:
    ListNode* swapNodes(ListNode* head, int k) {
        ListNode* fast = head;
        for (int i = 1; i < k; ++i) fast = fast->next;
        ListNode* first = fast;
        ListNode* slow = head;
        while (fast->next != nullptr) {
            fast = fast->next;
            slow = slow->next;
        }
        int t = first->val;
        first->val = slow->val;
        slow->val = t;
        return head;
    }
};
""",
            trace=r"""
function run(vals, k) {
  const a = vals.slice(), n = a.length; let fast = k - 1;
  A.step(`Move a pointer to the ${k}th node.`, A.list('list', a, { hl: { [fast]: 'cur' }, ptr: { [fast]: 'first' } }));
  let slow = 0;
  while (fast < n - 1) { fast++; slow++; A.step('Move fast and slow together; they stay k − 1 apart.', A.list('list', a, { hl: { [k - 1]: 'cur', [slow]: 'alt' }, ptr: { [k - 1]: 'first', [slow]: 'slow', ...(fast !== slow && fast !== k - 1 ? { [fast]: 'fast' } : {}) } })); }
  A.step(`fast is at the end, so slow is the ${k}th node from the end (value ${a[slow]}).`, A.list('list', a, { hl: { [k - 1]: 'cur', [slow]: 'alt' } }));
  [a[k - 1], a[slow]] = [a[slow], a[k - 1]];
  A.step(`Swap the values: [${a}].`, A.list('list', a, { hl: { [k - 1]: 'ok', [slow]: 'ok' } }));
}
A.scenario('Example', '[1,2,3,4,5], k = 2', () => run([1, 2, 3, 4, 5], 2));
""",
        ),
    ],
)
