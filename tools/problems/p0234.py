"""234. Palindrome Linked List"""

PROBLEM = dict(
    num=234,
    slug='palindrome-linked-list',
    title='Palindrome Linked List',
    diff='Easy',
    topic='Linked List',
    spec=r"""
Return `true` if a singly linked list reads the same forward and backward.

**Example**
```
1 → 2 → 2 → 1 → true,   1 → 2 → false
```

**Constraints**
* `1 <= n <= 10^5`

**Follow-up:** O(n) time and O(1) space.
""",
    test=r"""
static PalindromeLinkedList solution;

TEST(examples) {
    expectTrue(solution.isPalindrome(ListNode::of({1, 2, 2, 1})));
    expectFalse(solution.isPalindrome(ListNode::of({1, 2})));
    expectTrue(solution.isPalindrome(ListNode::of({1, 2, 3, 2, 1})));
}
""",
    versions=[
        dict(
            name='Copy the values',
            idea='Put the values into an array and compare from both ends.',
            approach=r"""
**Two pointers.** A singly linked list cannot be read backwards, but an array can. The list stays unchanged.

* Time: **O(n)** — one copy and half a comparison.
* Space: **O(n)** — the array.
""",
            code=r"""
class PalindromeLinkedList {
public:
    bool isPalindrome(ListNode* head) {
        std::vector<int> values;
        for (ListNode* node = head; node != nullptr; node = node->next) values.push_back(node->val);
        for (int i = 0, j = std::ssize(values) - 1; i < j; ++i, --j)
            if (values[i] != values[j]) return false;
        return true;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(L) {
  const V = []; A.step('Copy the values into an array.', A.list('list', L)); L.forEach((x, i) => { V.push(x); A.step(`Copy ${x}.`, A.list('list', L, { hl: { [i]: 'cur' } }), A.arr('values', V)); }); for (let i = 0, j = L.length - 1; i < j; i++, j--) { const o = L[i] === L[j]; A.step(`${L[i]} and ${L[j]} are ${o ? 'equal' : 'different'}.`, A.arr('values', V, { hl: { [i]: o ? 'ok' : 'bad', [j]: o ? 'ok' : 'bad' } })); if (!o) { A.step('No palindrome.', A.text('Result', false, 'bad')); return; } } A.step('All pairs are equal.', A.text('Result', true, 'ok'));
}
A.scenario('Odd length', '1→2→3→2→1', () => run([1, 2, 3, 2, 1]));
A.scenario('No palindrome', '1→2→3→1', () => run([1, 2, 3, 1]));
""",
        ),
        dict(
            name='Reverse second half',
            idea='Reverse the second half in place and compare it with the first half.',
            approach=r"""
**Half reversal.** Find the middle with slow/fast pointers, reverse the second half, then walk both halves comparing values.

* Time: **O(n)** — a few linear passes.
* Space: **O(1)** — pointers only.
""",
            code=r"""
class PalindromeLinkedList {
public:
    bool isPalindrome(ListNode* head) {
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
        for (ListNode *a = head, *b = prev; b != nullptr; a = a->next, b = b->next) {
            if (a->val != b->val) return false;
        }
        return true;
    }
};
""",
            trace=r"""
function run(vals) {
  const half2 = vals.slice(Math.ceil(vals.length / 2)).reverse();
  A.step('Find the middle and reverse the second half.', A.list('first half', vals.slice(0, vals.length - half2.length)), A.list('second half reversed', half2, { hl: half2.map((_, i) => [i, 'alt']) }));
  for (let i = 0; i < half2.length; i++) {
    const ok = vals[i] === half2[i];
    A.step(`${vals[i]} vs ${half2[i]}: ${ok ? 'equal' : 'different'}.`, A.list('first half', vals.slice(0, vals.length - half2.length), { hl: { [i]: ok ? 'ok' : 'bad' } }), A.list('second half reversed', half2, { hl: { [i]: ok ? 'ok' : 'bad' } }));
    if (!ok) { A.step('Not a palindrome.', A.text('Result', 'false', 'bad')); return; }
  }
  A.step('All pairs matched: a palindrome.', A.text('Result', 'true', 'ok'));
}
A.scenario('Odd length', '1→2→3→2→1', () => run([1, 2, 3, 2, 1]));
A.scenario('Not a palindrome', '1→2→3→1', () => run([1, 2, 3, 1]));
""",
        ),
    ],
)
