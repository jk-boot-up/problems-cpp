"""86. Partition List"""

PROBLEM = dict(
    num=86,
    slug='partition-list',
    title='Partition List',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Given the head of a linked list and a value `x`, rearrange it so that all nodes **less than** `x` come before nodes greater than or
equal to `x`. Keep the original relative order inside each part.

**Example 1**
```
Input:  1 → 4 → 3 → 2 → 5 → 2, x = 3
Output: 1 → 2 → 2 → 4 → 3 → 5
```

**Example 2**
```
Input:  2 → 1, x = 2
Output: 1 → 2
```

**Constraints**
* `0 <= n <= 200`; `-100 <= Node.val <= 100`; `-200 <= x <= 200`
""",
    test=r"""
static PartitionList solution;

TEST(example1) {
    expectEqual({1, 2, 2, 4, 3, 5}, ListNode::toArray(solution.partition(ListNode::of({1, 4, 3, 2, 5, 2}), 3)));
}

TEST(twoNodes) { expectEqual({1, 2}, ListNode::toArray(solution.partition(ListNode::of({2, 1}), 2))); }

TEST(empty) { expectTrue(solution.partition(nullptr, 0) == nullptr); }
""",
    versions=[
        dict(
            name='Collect the values',
            idea='Write the small values first and the others afterwards.',
            approach=r"""
**Two passes with a list.** Walk through the nodes twice: first for the values below `x`, then for the rest. The order inside both groups stays. At the end, the values are written back into the nodes.

* Time: **O(n)** — three walks.
* Space: **O(n)** — the values.
""",
            code=r"""
class PartitionList {
public:
    ListNode* partition(ListNode* head, int x) {
        std::vector<int> values;
        for (ListNode* node = head; node != nullptr; node = node->next)
            if (node->val < x) values.push_back(node->val);
        for (ListNode* node = head; node != nullptr; node = node->next)
            if (node->val >= x) values.push_back(node->val);
        int i = 0;
        for (ListNode* node = head; node != nullptr; node = node->next) node->val = values[i++];
        return head;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(L, x) {
  const V = []; A.step(`Values below ${x} go first.`, A.list('list', L)); for (const s of [true, false]) L.forEach((v, i) => { if (v < x !== s) return; V.push(v); A.step(`${s ? 'First' : 'Second'} walk: collect ${v}.`, A.list('list', L, { hl: { [i]: 'cur' } }), A.arr('values', V, { hl: { [V.length - 1]: s ? 'ok' : 'alt' } })); }); A.step('Write the values back into the nodes.', A.list('Result', V));
}
A.scenario('Six nodes', '1→4→3→2→5→2, x = 3', () => run([1, 4, 3, 2, 5, 2], 3));
A.scenario('Two nodes', '2→1, x = 2', () => run([2, 1], 2));
""",
        ),
        dict(
            name='Two chains',
            idea='Build two chains, nodes below x and the rest, preserving order, then join them.',
            approach=r"""
**Two dummy heads.** Append each node to the `less` chain or the `rest` chain. Then terminate `rest` and link `less`'s tail to `rest`'s head.

* Time: **O(n)** — one pass.
* Space: **O(1)** — nodes are re-linked, not copied.
""",
            code=r"""
class PartitionList {
public:
    ListNode* partition(ListNode* head, int x) {
        ListNode* lessHead = new ListNode(0);
        ListNode* restHead = new ListNode(0);
        ListNode* less = lessHead;
        ListNode* rest = restHead;
        for (ListNode* n = head; n != nullptr; n = n->next) {
            if (n->val < x) {
                less->next = n;
                less = n;
            } else {
                rest->next = n;
                rest = n;
            }
        }
        rest->next = nullptr;
        less->next = restHead->next;
        return lessHead->next;
    }
};
""",
            trace=r"""
function run(a, x) {
  const less = [], rest = [];
  A.step(`Send each node to one of two chains: less than ${x}, or the rest.`, A.list('list', a), A.list('less', less), A.list('rest', rest));
  a.forEach((v, i) => {
    (v < x ? less : rest).push(v);
    A.step(`${v} ${v < x ? '<' : '≥'} ${x}: append it to ${v < x ? 'less' : 'rest'}.`, A.list('list', a, { hl: { [i]: 'cur' } }), A.list('less', less, { hl: v < x ? { [less.length - 1]: 'ok' } : {} }), A.list('rest', rest, { hl: v >= x ? { [rest.length - 1]: 'alt' } : {} }));
  });
  const out = less.concat(rest);
  A.step('Link the tail of less to the head of rest.', A.list('result', out, { hl: out.map((_, i) => [i, i < less.length ? 'ok' : 'alt']) }));
}
A.scenario('Classic', '1→4→3→2→5→2, x = 3', () => run([1, 4, 3, 2, 5, 2], 3));
""",
        ),
    ],
)
