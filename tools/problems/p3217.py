"""3217. Delete Nodes From Linked List Present in Array"""

PROBLEM = dict(
    num=3217,
    slug='delete-nodes-from-linked-list-present-in-array',
    title='Delete Nodes From Linked List Present in Array',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Remove all nodes whose value occurs in `nums` from the linked list and return its head. At least one node remains.

**Example**
```
nums = [1,2,3], [1,2,3,4,5] → [4,5]
nums = [1], [1,2,1,2,1,2]   → [2,2,2]
```

**Constraints**
* up to `10^5` numbers and nodes
""",
    test=r"""
static DeleteNodesInArray solution;

TEST(examples) {
    expectEqual({4, 5}, ListNode::toArray(solution.modifiedList({1, 2, 3}, ListNode::of({1, 2, 3, 4, 5}))));
    expectEqual({2, 2, 2}, ListNode::toArray(solution.modifiedList({1}, ListNode::of({1, 2, 1, 2, 1, 2}))));
    expectEqual({1, 2, 3, 4}, ListNode::toArray(solution.modifiedList({5}, ListNode::of({1, 2, 3, 4}))));
}
""",
    versions=[
        dict(
            name='Search in the array',
            idea='Look through nums for every node.',
            approach=r"""
**Without extra memory.** The list is changed in the same way, but each question costs a complete search.

* Time: **O(n · m)** — one search per node.
* Space: **O(1)**
""",
            code=r"""
class DeleteNodesInArray {
public:
    ListNode* modifiedList(const std::vector<int>& nums, ListNode* head) {
        ListNode* dummy = new ListNode(0);
        dummy->next = head;
        for (ListNode* node = dummy; node->next != nullptr;) {
            bool found = false;
            for (int x : nums) found |= x == node->next->val;
            if (found) node->next = node->next->next;
            else node = node->next;
        }
        return dummy->next;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(N, L) {
  const K = []; let w = 0; A.step('Search each value in the array.', A.list('list', L), A.arr('nums', N)); L.forEach((v, i) => { const j = N.indexOf(v); w += N.length; if (j < 0) K.push(v); A.step(j < 0 ? `${v} is not in the array and stays.` : `${v} is in the array: remove it.`, A.list('list', L, { hl: { [i]: j < 0 ? 'ok' : 'bad' } }), A.arr('nums', N, { hl: { [j]: 'bad' } }), A.list('kept', K), A.vars({ comparisons: w })); }); A.step(`${K.length} node${K.length === 1 ? '' : 's'} left.`, A.list('Result', K));
}
A.scenario('Head is removed', 'nums = [1,2,3]', () => run([1, 2, 3], [1, 2, 3, 4, 5]));
""",
        ),
        dict(
            name='Set and dummy node',
            idea='A set answers whether a value must go; a dummy node makes the head a normal case.',
            approach=r"""
**Look ahead.** `node` is always the last node that stays. If the value behind it is in the set, skip that node by changing the link; otherwise, move on.

* Time: **O(n + m)** — `m` numbers for the set, `n` nodes.
* Space: **O(m)** — the set.
""",
            code=r"""
class DeleteNodesInArray {
public:
    ListNode* modifiedList(const std::vector<int>& nums, ListNode* head) {
        MyHashSet<int> remove;
        for (int x : nums) remove.insert(x);
        ListNode* dummy = new ListNode(0);
        dummy->next = head;
        for (ListNode* node = dummy; node->next != nullptr;) {
            if (remove.contains(node->next->val)) node->next = node->next->next;
            else node = node->next;
        }
        return dummy->next;
    }
};
""",
            trace=r"""
function run(N, L) {
  const S = new Set(N), K = [], X = {}; A.step('Put the values to remove into a set.', A.list('list', L), A.hashTable('remove', S)); L.forEach((v, i) => { const o = S.has(v); if (!o) K.push(v); X[i] = o ? 'bad' : 'ok'; A.step(o ? `${v} is in the set: skip this node.` : `${v} stays.`, A.list('list', L, { hl: { ...X, [i]: o ? 'bad' : 'cur' } }), A.hashTable('remove', S, { hl: v }), A.list('kept', K)); }); A.step(`${K.length} node${K.length === 1 ? '' : 's'} left.`, A.list('Result', K));
}
A.scenario('Head is removed', 'nums = [1,2,3]', () => run([1, 2, 3], [1, 2, 3, 4, 5]));
A.scenario('Every second node', 'nums = [1]', () => run([1], [1, 2, 1, 2, 1, 2]));
""",
        ),
    ],
)
