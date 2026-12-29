"""2130. Maximum Twin Sum of a Linked List"""

PROBLEM = dict(
    num=2130,
    slug='maximum-twin-sum-of-a-linked-list',
    title='Maximum Twin Sum of a Linked List',
    diff='Medium',
    topic='Linked List',
    spec=r"""
In a linked list of even length `n`, node `i` and node `n - 1 - i` are twins. Return the maximum twin sum.

**Example**
```
5→4→2→1 → 6,   4→2→2→3 → 7,   1→100000 → 100001
```

**Constraints**
* `n` is even, `2 <= n <= 10^5`
""",
    test=r"""
static MaximumTwinSum solution;

TEST(examples) {
    expectEqual(6, solution.pairSum(ListNode::of({5, 4, 2, 1})));
    expectEqual(7, solution.pairSum(ListNode::of({4, 2, 2, 3})));
    expectEqual(100001, solution.pairSum(ListNode::of({1, 100000})));
}
""",
    versions=[
        dict(
            name='Copy the values',
            idea='An array gives access from both ends.',
            approach=r"""
**Two pointers in an array.** The twin of place `i` is at `n - 1 - i`. A list cannot be read backwards, an array can.

* Time: **O(n)** — copy and half a pass.
* Space: **O(n)** — the values.
""",
            code=r"""
class MaximumTwinSum {
public:
    int pairSum(ListNode* head) {
        std::vector<int> values;
        for (ListNode* node = head; node != nullptr; node = node->next) values.push_back(node->val);
        int best = 0;
        for (int i = 0, j = std::ssize(values) - 1; i < j; ++i, --j) best = std::max(best, values[i] + values[j]);
        return best;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(L) {
  let b = 0; A.step('The list can be read in one direction only.', A.list('list', L)); A.step('Copy the values into an array.', A.arr('values', L)); for (let i = 0, j = L.length - 1; i < j; i++, j--) { const s = L[i] + L[j], n = s > b; if (n) b = s; A.step(`${L[i]} + ${L[j]} = ${s}${n ? ', a new maximum' : ''}.`, A.arr('values', L, { hl: { [i]: n ? 'ok' : 'cur', [j]: n ? 'ok' : 'cur' } }), A.vars({ best: b })); } A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Four nodes', '4→2→2→3', () => run([4, 2, 2, 3]));
A.scenario('Six nodes', '1→8→3→5→2→7', () => run([1, 8, 3, 5, 2, 7]));
""",
        ),
        dict(
            name='Reverse second half',
            idea='Reverse the second half, then walk both halves together adding twins.',
            approach=r"""
**Half reversal.** Find the middle with slow/fast pointers, reverse the second half, then walk the first half and the reversed second half in
step, summing twins.

* Time: **O(n)** — a few passes.
* Space: **O(1)** — pointers only.
""",
            code=r"""
class MaximumTwinSum {
public:
    int pairSum(ListNode* head) {
        ListNode* slow = head;
        ListNode* fast = head;
        while (fast != nullptr && fast->next != nullptr) {
            slow = slow->next;
            fast = fast->next->next;
        }
        ListNode* prev = nullptr;
        while (slow != nullptr) {
            ListNode* next = slow->next;
            slow->next = prev;
            prev = slow;
            slow = next;
        }
        int best = 0;
        for (ListNode *a = head, *b = prev; b != nullptr; a = a->next, b = b->next)
            best = std::max(best, a->val + b->val);
        return best;
    }
};
""",
            trace=r"""
function run(v) {
  const half = v.length / 2, first = v.slice(0, half), second = v.slice(half).reverse();
  A.step('Reverse the second half so twins line up.', A.list('first half', first), A.list('second half reversed', second, { hl: second.map((_, i) => [i, 'alt']) }));
  let best = 0;
  first.forEach((x, i) => { const s = x + second[i]; best = Math.max(best, s); A.step(`Twins ${x} + ${second[i]} = ${s}. Best ${best}.`, A.list('first half', first, { hl: { [i]: 'cur' } }), A.list('second half reversed', second, { hl: { [i]: 'cur' } }), A.vars({ best })); });
  A.step(`Maximum twin sum: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Four nodes', '4→2→2→3', () => run([4, 2, 2, 3]));
""",
        ),
    ],
)
