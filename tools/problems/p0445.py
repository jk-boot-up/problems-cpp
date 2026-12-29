"""445. Add Two Numbers II"""

PROBLEM = dict(
    num=445,
    slug='add-two-numbers-ii',
    title='Add Two Numbers II',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Two non-empty linked lists hold non-negative integers with the **most significant digit first**. Return their sum as a list in the same
order, without reversing the input lists.

**Example**
```
[7,2,4,3] + [5,6,4] → [7,8,0,7]    (7243 + 564 = 7807)
[2,4,3]   + [5,6,4] → [8,0,7]
[0] + [0]           → [0]
```

**Constraints**
* `1 <= length <= 100`; no leading zeros except the number 0
""",
    test=r"""
static AddTwoNumbersII solution;

TEST(examples) {
    expectEqual({7, 8, 0, 7},
                ListNode::toArray(solution.addTwoNumbers(ListNode::of({7, 2, 4, 3}), ListNode::of({5, 6, 4}))));
    expectEqual({8, 0, 7}, ListNode::toArray(solution.addTwoNumbers(ListNode::of({2, 4, 3}), ListNode::of({5, 6, 4}))));
    expectEqual({0}, ListNode::toArray(solution.addTwoNumbers(ListNode::of({0}), ListNode::of({0}))));
    expectEqual({1, 0}, ListNode::toArray(solution.addTwoNumbers(ListNode::of({5}), ListNode::of({5}))));
    expectEqual({1, 0, 0, 0}, ListNode::toArray(solution.addTwoNumbers(ListNode::of({9, 9, 9}), ListNode::of({1}))));
}
""",
    versions=[
        dict(
            name='Two stacks',
            idea='Digits are stored most-significant first, so push them on stacks to add from the end.',
            approach=r"""
**Stacks.** Push each list's digits onto a stack, so popping yields digits from least significant. Add with a carry, and **prepend** each
result digit as a new head node, which builds the answer in the right order.

* Time: **O(m + n)** — each digit is pushed and popped once.
* Space: **O(m + n)** — the stacks.
""",
            code=r"""
class AddTwoNumbersII {
public:
    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
        std::stack<int> a;
        std::stack<int> b;
        for (ListNode* n = l1; n != nullptr; n = n->next) a.push(n->val);
        for (ListNode* n = l2; n != nullptr; n = n->next) b.push(n->val);
        ListNode* head = nullptr;
        int carry = 0;
        while (!a.empty() || !b.empty() || carry > 0) {
            int sum = carry + (a.empty() ? 0 : takeTop(a)) + (b.empty() ? 0 : takeTop(b));
            head = new ListNode(sum % 10, head);
            carry = sum / 10;
        }
        return head;
    }
};
""",
            trace=r"""
function run(x, y) {
  const a = x.slice(), b = y.slice(), out = []; let carry = 0;
  A.step('Push each list onto a stack; the last digit ends up on top.', A.list('l1', x), A.list('l2', y), A.stack('stack 1', a), A.stack('stack 2', b));
  while (a.length || b.length || carry) {
    const p = a.length ? a.pop() : 0, q = b.length ? b.pop() : 0, s = p + q + carry;
    out.unshift(s % 10);
    A.step(`Pop ${p} and ${q}; ${p} + ${q} + carry ${carry} = ${s}. New head node ${s % 10}, carry ${Math.floor(s / 10)}.`, A.stack('stack 1', a), A.stack('stack 2', b), A.list('result', out, { hl: { 0: 'ok' } }));
    carry = Math.floor(s / 10);
  }
  A.step(`Sum: [${out}].`, A.list('result', out));
}
A.scenario('Example', '[7,2,4,3] + [5,6,4]', () => run([7, 2, 4, 3], [5, 6, 4]));
A.scenario('Final carry', '[9,9,9] + [1]', () => run([9, 9, 9], [1]));
""",
        ),
        dict(
            name='Reverse the lists',
            idea='Turn both lists around, add from the lowest digit, and build the result backwards.',
            approach=r"""
**No extra memory.** After reversing, the lowest digits are in front, as in "Add Two Numbers". Each new digit is put in front of the result, so the result already has the right order. The input lists are changed.

* Time: **O(m + n)** — reversing and adding.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class AddTwoNumbersII {
public:
    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
        ListNode* a = reverse(l1);
        ListNode* b = reverse(l2);
        ListNode* result = nullptr;
        int carry = 0;
        while (a != nullptr || b != nullptr || carry > 0) {
            if (a != nullptr) {
                carry += a->val;
                a = a->next;
            }
            if (b != nullptr) {
                carry += b->val;
                b = b->next;
            }
            result = new ListNode(carry % 10, result);
            carry /= 10;
        }
        return result;
    }

private:
    ListNode* reverse(ListNode* node) {
        ListNode* before = nullptr;
        while (node != nullptr) {
            ListNode* next = node->next;
            node->next = before;
            before = node;
            node = next;
        }
        return before;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(x, y) {
  A.step('The highest digits are in front.', A.list('l1', x), A.list('l2', y)); const a = x.slice().reverse(), b = y.slice().reverse(), R = []; let c = 0; A.step('Reverse both lists.', A.list('l1', a), A.list('l2', b)); for (let i = 0; i < Math.max(a.length, b.length) || c; i++) { const p = a[i] ?? 0, q = b[i] ?? 0, s = p + q + c; R.unshift(s % 10); A.step(`${p} + ${q} + ${c} = ${s}: put ${s % 10} in front, carry ${s > 9 ? 1 : 0}.`, A.list('l1', a, { hl: { [i]: 'cur' } }), A.list('l2', b, { hl: { [i]: 'cur' } }), A.list('result', R, { hl: { 0: 'ok' } })); c = s > 9 ? 1 : 0; } A.step('Done.', A.list('Result', R));
}
A.scenario('Different lengths', '7243 + 564', () => run([7, 2, 4, 3], [5, 6, 4]));
A.scenario('One more digit', '999 + 1', () => run([9, 9, 9], [1]));
""",
        ),
    ],
)
