"""92. Reverse Linked List II"""

PROBLEM = dict(
    num=92,
    slug='reverse-linked-list-ii',
    title='Reverse Linked List II',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Given the `head` of a singly linked list and positions `left <= right` (1-based), reverse the nodes from position `left` to
`right` and return the list.

**Example 1**
```
Input:  head = 1 → 2 → 3 → 4 → 5, left = 2, right = 4
Output: 1 → 4 → 3 → 2 → 5
```

**Example 2**
```
Input:  head = 5, left = 1, right = 1
Output: 5
```

**Constraints**
* `1 <= n <= 500`; `1 <= left <= right <= n`

**Follow-up:** one pass.
""",
    test=r"""
static ReverseLinkedListII solution;

TEST(middle) {
    expectEqual({1, 4, 3, 2, 5}, ListNode::toArray(solution.reverseBetween(ListNode::of({1, 2, 3, 4, 5}), 2, 4)));
}

TEST(single) { expectEqual({5}, ListNode::toArray(solution.reverseBetween(ListNode::of({5}), 1, 1))); }

TEST(whole) { expectEqual({3, 2, 1}, ListNode::toArray(solution.reverseBetween(ListNode::of({1, 2, 3}), 1, 3))); }
""",
    versions=[
        dict(
            name='Swap the values',
            idea='Store the nodes in an array and exchange the values between both positions.',
            approach=r"""
**Two pointers on an array.** With all nodes in a list, start at `left` and `right` and swap values towards the middle. The links stay unchanged. This is simple, but it changes the contents of nodes, which is not always allowed.

* Time: **O(n)** — one pass and at most `n / 2` swaps.
* Space: **O(n)** — the list of nodes.
""",
            code=r"""
class ReverseLinkedListII {
public:
    ListNode* reverseBetween(ListNode* head, int left, int right) {
        std::vector<ListNode*> nodes;
        for (ListNode* node = head; node != nullptr; node = node->next) nodes.push_back(node);
        for (int i = left - 1, j = right - 1; i < j; ++i, --j) {
            int t = nodes[i]->val;
            nodes[i]->val = nodes[j]->val;
            nodes[j]->val = t;
        }
        return head;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(L, l, r) {
  const a = L.slice(); A.step('Store all nodes in an array.', A.list('list', a)); A.step(`Reverse the values from position ${l} to ${r}.`, A.arr('nodes', a, { range: [l - 1, r - 1] })); let i = l - 1, j = r - 1; for (; i < j; i++, j--) { A.step(`Swap ${a[i]} and ${a[j]}.`, A.arr('nodes', a, { hl: { [i]: 'cur', [j]: 'cur' } })); [a[i], a[j]] = [a[j], a[i]]; A.step('Both are in place.', A.arr('nodes', a, { hl: { [i]: 'ok', [j]: 'ok' } })); } A.step(i === j ? `The middle ${a[i]} stays.` : 'Both pointers have met.', A.arr('nodes', a, { range: [l - 1, r - 1] })); A.step('Done.', A.list('Result', a));
}
A.scenario('Middle section', 'left = 2, right = 4', () => run([1, 2, 3, 4, 5], 2, 4));
A.scenario('Whole list', 'left = 1, right = 4', () => run([1, 2, 3, 4], 1, 4));
""",
        ),
        dict(
            name='One pass, head insertion',
            idea='Walk to the node before position left, then repeatedly move the next node to the front of the sub-list.',
            approach=r"""
**Head insertion.** Use a dummy node and move `prev` to the node just before `left`. Let `cur = prev->next`; `right - left` times,
take the node after `cur` and insert it right after `prev`. Each move pushes one more node to the front of the reversed part.

* Time: **O(n)** — one walk to `left`, then `right - left` constant-time moves.
* Space: **O(1)** — a few pointers.
""",
            code=r"""
class ReverseLinkedListII {
public:
    ListNode* reverseBetween(ListNode* head, int left, int right) {
        ListNode* dummy = new ListNode(0, head);
        ListNode* prev = dummy;
        for (int i = 1; i < left; ++i) prev = prev->next;
        ListNode* cur = prev->next;
        for (int i = 0; i < right - left; ++i) {
            ListNode* move = cur->next;
            cur->next = move->next;
            move->next = prev->next;
            prev->next = move;
        }
        return dummy->next;
    }
};
""",
            trace=r"""
function run(vals, left, right) {
  const a = vals.slice();
  const p = left - 2; // index of prev (-1 = dummy)
  A.step(`Reverse positions ${left} to ${right}. prev stops just before position ${left}; cur is the first node of the section.`, A.list('list', a, { range: [left - 1, right - 1], ptr: [...(p >= 0 ? [[p, 'prev']] : []), [left - 1, 'cur']] }));
  let curIdx = left - 1;
  for (let k = 0; k < right - left; k++) {
    const moveIdx = curIdx + 1, v = a[moveIdx];
    a.splice(moveIdx, 1); a.splice(left - 1, 0, v); curIdx++;
    A.step(`Take ${v}, the node after cur, and insert it right after prev. It is now at the front of the section.`, A.list('list', a, { range: [left - 1, right - 1], ptr: [...(p >= 0 ? [[p, 'prev']] : []), [curIdx, 'cur']], hl: { [left - 1]: 'ok', [curIdx]: 'cur' } }));
  }
  A.step(`Positions ${left} to ${right} are reversed in one pass.`, A.list('list', a, { hl: a.map((_, i) => [i, i >= left - 1 && i <= right - 1 ? 'ok' : '']) }), A.text('Result', a.join(' → '), 'ok'));
}
A.scenario('Middle section', '1→2→3→4→5, left = 2, right = 4', () => run([1, 2, 3, 4, 5], 2, 4));
A.scenario('Whole list', '1→2→3, left = 1, right = 3', () => run([1, 2, 3], 1, 3));
""",
        ),
    ],
)
