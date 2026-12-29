"""1290. Convert Binary Number in a Linked List to Integer"""

PROBLEM = dict(
    num=1290,
    slug='convert-binary-number-in-a-linked-list-to-integer',
    title='Convert Binary Number in a Linked List to Integer',
    diff='Easy',
    topic='Linked List',
    spec=r"""
A linked list of 0s and 1s is a binary number with the highest digit first. Return its decimal value.

**Example**
```
[1,0,1] → 5
[0]     → 0
```

**Constraints**
* at most 30 nodes
""",
    test=r"""
static BinaryListToInteger solution;

TEST(examples) {
    expectEqual(5, solution.getDecimalValue(ListNode::of({1, 0, 1})));
    expectEqual(0, solution.getDecimalValue(ListNode::of({0})));
    expectEqual(18880, solution.getDecimalValue(ListNode::of({1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0})));
}
""",
    versions=[
        dict(
            name='Build a string and parse it',
            idea='Collect the digits and let the library convert them.',
            approach=r"""
**Two steps.** Append each digit to a string, then parse it in base 2.

* Time: **O(n)** — collecting and parsing.
* Space: **O(n)** — the string.
""",
            code=r"""
class BinaryListToInteger {
public:
    int getDecimalValue(ListNode* head) {
        std::string bits;
        for (ListNode* n = head; n != nullptr; n = n->next) bits += std::to_string(n->val);
        return std::stoi(bits, nullptr, 2);
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  let s = ''; A.step('Collect the digits.', A.list('list', a)); a.forEach((x, i) => { s += x; A.step(`Append ${x}.`, A.list('list', a, { hl: { [i]: 'cur' } }), A.text('bits', s)); }); const w = [...s].flatMap((c, i) => (c === '1' ? [2 ** (s.length - 1 - i)] : [])); A.step(`"${s}" in base 2 is ${w.join(' + ') || 0} = ${parseInt(s, 2)}.`, A.text('Result', parseInt(s, 2), 'ok'));
}
A.scenario('Twenty-two', '[1,0,1,1,0]', () => run([1, 0, 1, 1, 0]));
""",
        ),
        dict(
            name='Shift and add',
            idea='Each new digit doubles what was read before.',
            approach=r"""
**Horner's rule.** Start with 0. For every node, shift the value left by one bit and put in the new digit.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class BinaryListToInteger {
public:
    int getDecimalValue(ListNode* head) {
        int value = 0;
        for (ListNode* n = head; n != nullptr; n = n->next) value = (value << 1) | n->val;
        return value;
    }
};
""",
            trace=r"""
function run(a) {
  let v = 0; A.step('Start with 0.', A.list('list', a), A.vars({ value: 0 })); a.forEach((x, i) => { const o = v; v = v * 2 + x; A.step(`${o} × 2 + ${x} = ${v}.`, A.list('list', a, { hl: { [i]: 'cur' } }), A.vars({ value: v, binary: v.toString(2) })); }); A.step(`Decimal value: ${v}.`, A.text('Result', v, 'ok'));
}
A.scenario('Five', '[1,0,1]', () => run([1, 0, 1]));
A.scenario('Twenty-two', '[1,0,1,1,0]', () => run([1, 0, 1, 1, 0]));
""",
        ),
    ],
)
