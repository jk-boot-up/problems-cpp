"""1171. Remove Zero Sum Consecutive Nodes from Linked List"""

PROBLEM = dict(
    num=1171,
    slug='remove-zero-sum-consecutive-nodes-from-linked-list',
    title='Remove Zero Sum Consecutive Nodes from Linked List',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Repeatedly delete consecutive nodes whose sum is 0 until there are none. Return the head of the remaining list; any valid result is accepted.

**Example**
```
[1,2,-3,3,1]  → [3,1]
[1,2,3,-3,4]  → [1,2,4]
[1,2,3,-3,-2] → [1]
```

**Constraints**
* up to `1000` nodes
""",
    test=r"""
static RemoveZeroSumNodes solution;

TEST(examples) {
    expectEqual({3, 1}, ListNode::toArray(solution.removeZeroSumSublists(ListNode::of({1, 2, -3, 3, 1}))));
    expectEqual({1, 2, 4}, ListNode::toArray(solution.removeZeroSumSublists(ListNode::of({1, 2, 3, -3, 4}))));
    expectEqual({1}, ListNode::toArray(solution.removeZeroSumSublists(ListNode::of({1, 2, 3, -3, -2}))));
    expectTrue(solution.removeZeroSumSublists(ListNode::of({1, -1})) == nullptr);
}
""",
    versions=[
        dict(
            name='Search from each node',
            idea='From each node, look for the farthest end of a sum of 0 and skip it.',
            approach=r"""
**Two loops.** For each node, add up the following values. Whenever the sum becomes 0, link past everything seen so far, then keep looking for a longer one.

* Time: **O(n²)** — a scan for each remaining node.
* Space: **O(1)**
""",
            code=r"""
class RemoveZeroSumNodes {
public:
    ListNode* removeZeroSumSublists(ListNode* head) {
        ListNode* dummy = new ListNode(0);
        dummy->next = head;
        for (ListNode* before = dummy; before != nullptr; before = before->next) {
            int sum = 0;
            for (ListNode* n = before->next; n != nullptr; n = n->next) {
                sum += n->val;
                if (sum == 0) before->next = n->next;
            }
        }
        return dummy->next;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(v) {
  let a = ['dummy', ...v]; A.step('From each node, add up what follows.', A.list('list', a)); for (let i = 0; i < a.length; i++) { let s = 0, e = 0; for (let j = i + 1; j < a.length; j++) { s += a[j]; if (!s) e = j; } if (e) { A.step(`After position ${i}: nodes ${i + 1} to ${e} add up to 0.`, A.list('list', a, { hl: { [i]: 'cur', ...Object.fromEntries(a.map((_, q) => [q, q]).filter(([q]) => q > i && q <= e).map(([q]) => [q, 'bad'])) } })); a = [...a.slice(0, i + 1), ...a.slice(e + 1)]; A.step('Link past them.', A.list('list', a, { hl: { [i]: 'ok' } })); } else A.step(`After position ${i}: no sum of 0 starts here.`, A.list('list', a, { hl: { [i]: 'cur' } })); } A.step('These nodes remain.', A.list('Result', a.slice(1)));
}
A.scenario('Zero sum at the head', '[1,2,-3,3,1]', () => run([1, 2, -3, 3, 1]));
""",
        ),
        dict(
            name='Last node for each prefix sum',
            idea='Two equal prefix sums enclose nodes with the sum 0; link the first directly behind the last.',
            approach=r"""
**Two passes.** First, store for each prefix sum the *last* node where it occurs; later nodes overwrite earlier ones. Second, walk again from a dummy node: from a node with prefix sum `s`, everything up to the last node with the same `s` sums to 0, so link behind that node.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the map.
""",
            code=r"""
class RemoveZeroSumNodes {
public:
    ListNode* removeZeroSumSublists(ListNode* head) {
        ListNode* dummy = new ListNode(0);
        dummy->next = head;
        MyHashMap<int, ListNode*> last;
        int sum = 0;
        for (ListNode* n = dummy; n != nullptr; n = n->next) last[sum += n->val] = n;
        sum = 0;
        for (ListNode* n = dummy; n != nullptr; n = n->next) n->next = last.at(sum += n->val)->next;
        return dummy->next;
    }
};
""",
            trace=r"""
function run(v) {
  const a = [0, ...v], P = []; let s = 0; const M = new Map(); a.forEach((x, i) => { s += x; P.push(s); M.set(s, i); }); A.step('Put a dummy node with 0 in front.', A.list('list', a)); A.step('Compute all prefix sums.', A.list('list', a), A.arr('prefix sums', P)); A.step('Remember the last position of each sum.', A.arr('prefix sums', P), A.hashTable('last position', M)); const k = []; for (let i = 0; i < a.length;) { k.push(i); const j = M.get(P[i]); A.step(j > i ? `Sum ${P[i]} occurs last at ${j}: nodes ${i + 1} to ${j} add up to 0. Skip them.` : `Sum ${P[i]} does not occur later: go on.`, A.list('list', a, { hl: { ...Object.fromEntries(a.map((_, q) => [q, q > i && q <= j ? 'bad' : k.includes(q) ? 'ok' : ''])), [i]: 'cur' } }), A.arr('prefix sums', P, { hl: { [i]: 'cur', ...(j > i ? { [j]: 'ok' } : {}) } })); i = j + 1; } A.step('These nodes remain.', A.list('Result', k.slice(1).map(i => a[i])));
}
A.scenario('Zero sum at the head', '[1,2,-3,3,1]', () => run([1, 2, -3, 3, 1]));
A.scenario('Nested zero sums', '[1,2,3,-3,-2]', () => run([1, 2, 3, -3, -2]));
""",
        ),
    ],
)
