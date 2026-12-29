"""328. Odd Even Linked List"""

PROBLEM = dict(
    num=328,
    slug='odd-even-linked-list',
    title='Odd Even Linked List',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Group all nodes at **odd positions** (1st, 3rd, …) first, followed by nodes at even positions, keeping relative order within each group.
Use O(1) extra space and O(n) time.

**Example**
```
1 → 2 → 3 → 4 → 5        becomes 1 → 3 → 5 → 2 → 4
2 → 1 → 3 → 5 → 6 → 4 → 7 becomes 2 → 3 → 6 → 7 → 1 → 5 → 4
```

**Constraints**
* `0 <= n <= 10^4`
""",
    test=r"""
static OddEvenLinkedList solution;

TEST(examples) {
    expectEqual({1, 3, 5, 2, 4}, ListNode::toArray(solution.oddEvenList(ListNode::of({1, 2, 3, 4, 5}))));
    expectEqual({2, 3, 6, 7, 1, 5, 4}, ListNode::toArray(solution.oddEvenList(ListNode::of({2, 1, 3, 5, 6, 4, 7}))));
    expectTrue(solution.oddEvenList(nullptr) == nullptr);
}
""",
    versions=[
        dict(
            name='Collect in two passes',
            idea='Put the nodes at odd positions into a list first, then those at even ones.',
            approach=r"""
**New order in an array.** Store all nodes, take every second one from index 0, then every second one from index 1, and link them in this order.

* Time: **O(n)** — three passes.
* Space: **O(n)** — the list of nodes.
""",
            code=r"""
class OddEvenLinkedList {
public:
    ListNode* oddEvenList(ListNode* head) {
        std::vector<ListNode*> nodes;
        for (ListNode* node = head; node != nullptr; node = node->next) nodes.push_back(node);
        ListNode* dummy = new ListNode(0);
        ListNode* tail = dummy;
        for (int start = 0; start < 2; ++start) {
            for (int i = start; i < std::ssize(nodes); i += 2) {
                tail->next = nodes[i];
                tail = tail->next;
            }
        }
        tail->next = nullptr;
        return dummy->next;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(L) {
  const O = []; A.step('Store all nodes.', A.arr('nodes', L)); for (const s of [0, 1]) for (let i = s; i < L.length; i += 2) { O.push(L[i]); A.step(`${s ? 'Even' : 'Odd'} position ${i + 1}: append ${L[i]}.`, A.arr('nodes', L, { hl: { [i]: s ? 'alt' : 'cur' } }), A.list('new list', O, { hl: { [O.length - 1]: 'ok' } })); } A.step('The last node points to nothing.', A.list('Result', O));
}
A.scenario('Five nodes', '1→2→3→4→5', () => run([1, 2, 3, 4, 5]));
A.scenario('Values in any order', '2→1→3→5', () => run([2, 1, 3, 5]));
""",
        ),
        dict(
            name='Two interleaved chains',
            idea='Build the odd-position chain and the even-position chain in one pass, then attach evens after odds.',
            approach=r"""
**Leapfrog.** `odd` and `even` walk two steps at a time, each skipping over the other's nodes: `odd->next = even->next`,
`even->next = odd->next`. Finally link the odd tail to the saved even head.

* Time: **O(n)** — one pass.
* Space: **O(1)** — pointers only.
""",
            code=r"""
class OddEvenLinkedList {
public:
    ListNode* oddEvenList(ListNode* head) {
        if (head == nullptr) return nullptr;
        ListNode* odd = head;
        ListNode* even = head->next;
        ListNode* evenHead = even;
        while (even != nullptr && even->next != nullptr) {
            odd->next = even->next;
            odd = odd->next;
            even->next = odd->next;
            even = even->next;
        }
        odd->next = evenHead;
        return head;
    }
};
""",
            trace=r"""
function run(vals) {
  const odd = [], even = [];
  A.step('Walk the list once, sending positions 1, 3, 5, … to the odd chain and 2, 4, … to the even chain.', A.list('list', vals));
  vals.forEach((v, i) => { (i % 2 ? even : odd).push(v); A.step(`Position ${i + 1} (${v}) joins the ${i % 2 ? 'even' : 'odd'} chain.`, A.list('list', vals, { hl: { [i]: i % 2 ? 'alt' : 'sel' } }), A.list('odd', odd), A.list('even', even)); });
  const out = odd.concat(even);
  A.step('Link the end of the odd chain to the head of the even chain.', A.list('result', out, { hl: out.map((_, i) => [i, i < odd.length ? 'sel' : 'alt']) }));
}
A.scenario('Five nodes', '1→2→3→4→5', () => run([1, 2, 3, 4, 5]));
""",
        ),
    ],
)
