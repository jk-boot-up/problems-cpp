"""2. Add Two Numbers"""

PROBLEM = dict(
    num=2,
    slug='add-two-numbers',
    title='Add Two Numbers',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Two non-negative integers are stored as linked lists with their digits in **reverse order** (ones digit first), one digit per node.
Return their sum as a linked list in the same format. Neither number has leading zeros, except the number 0 itself.

**Example 1**
```
Input:  l1 = 2 → 4 → 3, l2 = 5 → 6 → 4    (342 + 465)
Output: 7 → 0 → 8                         (807)
```

**Example 2**
```
Input:  l1 = 9 → 9 → 9 → 9, l2 = 9 → 9
Output: 8 → 9 → 0 → 0 → 1
```

**Constraints**
* Each list has `1..100` nodes; `0 <= Node.val <= 9`.
""",
    test=r"""
static AddTwoNumbers solution;

TEST(example1) {
    expectEqual({7, 0, 8}, ListNode::toArray(solution.addTwoNumbers(ListNode::of({2, 4, 3}), ListNode::of({5, 6, 4}))));
}

TEST(zeros) { expectEqual({0}, ListNode::toArray(solution.addTwoNumbers(ListNode::of({0}), ListNode::of({0})))); }

TEST(carryOut) {
    expectEqual({8, 9, 0, 0, 1},
                ListNode::toArray(solution.addTwoNumbers(ListNode::of({9, 9, 9, 9}), ListNode::of({9, 9}))));
}
""",
    versions=[
        dict(
            name='Write out both numbers',
            idea='Write both lists as decimal numbers, add these, and split the sum into digits.',
            approach=r"""
**Text arithmetic.** The lists hold the digits in reverse order, so each new digit goes to the front of the text. The numbers can have 100 digits, too many for a `long long`, so large integer is needed.

* Time: **O(n²)** — converting long numbers to and from decimal text; `n` is the longer length.
* Space: **O(n)** — texts and numbers.
""",
            code=r"""
class AddTwoNumbers {
public:
    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
        ListNode* head = nullptr;
        for (char c : add(number(l1), number(l2))) {
            auto* node = new ListNode(c - '0');
            node->next = head;
            head = node;
        }
        return head;
    }

private:
    /** The decimal text of the number: the list stores its lowest digit first. */
    std::string number(const ListNode* list) {
        std::string digits;
        for (; list != nullptr; list = list->next) digits += std::to_string(list->val);
        std::reverse(digits.begin(), digits.end());
        return digits;
    }

    /** Adds two decimal numbers of any length; C++ has no built-in big integer. */
    std::string add(const std::string& a, const std::string& b) {
        std::string sum;
        int carry = 0;
        for (int i = std::ssize(a) - 1, j = std::ssize(b) - 1; i >= 0 || j >= 0 || carry > 0; --i, --j) {
            int digit = carry + (i >= 0 ? a[i] - '0' : 0) + (j >= 0 ? b[j] - '0' : 0);
            sum += static_cast<char>('0' + digit % 10);
            carry = digit / 10;
        }
        std::reverse(sum.begin(), sum.end());
        return sum;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, b) {
  const N = x => BigInt([...x].reverse().join('')), p = N(a), q = N(b), s = String(p + q); let L = []; A.step('The last digit comes first in each list.', A.list('l1', a), A.list('l2', b)); A.step(`Read backwards: ${p} and ${q}.`, A.vars({ 'number 1': String(p), 'number 2': String(q) })); A.step(`Add them: ${s}.`, A.chars('sum', s)); [...s].forEach((c, i) => { L = [+c, ...L]; A.step(`Put ${c} in front of the list.`, A.chars('sum', s, { hl: { [i]: 'cur' } }), A.list('result', L, { hl: { 0: 'ok' } })); }); A.step('Done.', A.list('Result', L));
}
A.scenario('Equal length', '342 + 465', () => run([2, 4, 3], [5, 6, 4]));
A.scenario('One digit more', '9999 + 99', () => run([9, 9, 9, 9], [9, 9]));
""",
        ),
        dict(
            name='Digit-by-digit with carry',
            idea='Digits are stored lowest first, so add them pairwise like on paper, carrying into the next node.',
            approach=r"""
**Schoolbook addition.** Walk both lists together; `sum = x + y + carry`, emit `sum % 10`, carry `sum / 10`. Continue while
either list has nodes or a carry remains. A dummy head keeps the code simple.

* Time: **O(max(m, n))** — one step per digit.
* Space: **O(1)** — apart from the output list.
""",
            code=r"""
class AddTwoNumbers {
public:
    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
        ListNode* dummy = new ListNode(0);
        ListNode* tail = dummy;
        int carry = 0;
        while (l1 != nullptr || l2 != nullptr || carry != 0) {
            int sum = carry;
            if (l1 != nullptr) {
                sum += l1->val;
                l1 = l1->next;
            }
            if (l2 != nullptr) {
                sum += l2->val;
                l2 = l2->next;
            }
            tail->next = new ListNode(sum % 10);
            tail = tail->next;
            carry = sum / 10;
        }
        return dummy->next;
    }
};
""",
            trace=r"""
function run(a, b) {
  const out = []; let carry = 0, i = 0;
  A.step(`The lists hold ${[...a].reverse().join('')} and ${[...b].reverse().join('')}, ones digit first. Add them column by column.`, A.list('l1', a), A.list('l2', b), A.list('sum', out));
  while (i < a.length || i < b.length || carry) {
    const x = a[i] ?? 0, y = b[i] ?? 0, s = x + y + carry;
    out.push(s % 10);
    A.step(`${x} + ${y}${carry ? ' + carry 1' : ''} = ${s}. Write ${s % 10}${s >= 10 ? ' and carry 1' : ''}.`, A.list('l1', a, { hl: { [i]: 'cur' } }), A.list('l2', b, { hl: { [i]: 'cur' } }), A.list('sum', out, { hl: { [out.length - 1]: 'ok' } }), A.vars({ carry: Math.floor(s / 10) }));
    carry = Math.floor(s / 10); i++;
  }
  A.step(`The sum is ${[...out].reverse().join('')}.`, A.list('sum', out, { hl: out.map((_, k) => [k, 'ok']) }), A.text('Result', out.join(' → '), 'ok'));
}
A.scenario('342 + 465', 'l1 = 2→4→3, l2 = 5→6→4', () => run([2, 4, 3], [5, 6, 4]));
A.scenario('Carry out', 'l1 = 9→9→9→9, l2 = 9→9', () => run([9, 9, 9, 9], [9, 9]));
""",
        ),
    ],
)
