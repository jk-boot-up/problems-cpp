"""2074. Reverse Nodes in Even Length Groups"""

PROBLEM = dict(
    num=2074,
    slug='reverse-nodes-in-even-length-groups',
    title='Reverse Nodes in Even Length Groups',
    diff='Medium',
    topic='Linked List',
    spec=r"""
The nodes are divided into groups of 1, 2, 3, … nodes; the last group may be incomplete. Reverse every group whose real length is even and return the head.

**Example**
```
[5,2,6,3,9,1,7,3,8,4] → [5,6,2,3,9,1,4,8,3,7]
[1,1,0,6]             → [1,0,1,6]
[1,1,0,6,5]           → [1,0,1,5,6]
```

**Constraints**
* up to `10^5` nodes
""",
    test=r"""
static ReverseEvenLengthGroups solution;

TEST(examples) {
    expectEqual({5, 6, 2, 3, 9, 1, 4, 8, 3, 7},
                ListNode::toArray(solution.reverseEvenLengthGroups(ListNode::of({5, 2, 6, 3, 9, 1, 7, 3, 8, 4}))));
    expectEqual({1, 0, 1, 6}, ListNode::toArray(solution.reverseEvenLengthGroups(ListNode::of({1, 1, 0, 6}))));
    expectEqual({1, 0, 1, 5, 6}, ListNode::toArray(solution.reverseEvenLengthGroups(ListNode::of({1, 1, 0, 6, 5}))));
    expectEqual({2, 1}, ListNode::toArray(solution.reverseEvenLengthGroups(ListNode::of({2, 1}))));
}
""",
    versions=[
        dict(
            name='Swap values in an array',
            idea='Copy the values, reverse the even groups there, and write them back.',
            approach=r"""
**Array first.** Indices make the group borders easy to compute. The nodes stay where they are; only their values change.

* Time: **O(n)** — copying, reversing and writing back.
* Space: **O(n)** — the array.
""",
            code=r"""
class ReverseEvenLengthGroups {
public:
    ListNode* reverseEvenLengthGroups(ListNode* head) {
        std::vector<int> values;
        for (ListNode* n = head; n != nullptr; n = n->next) values.push_back(n->val);
        for (int from = 0, size = 1; from < std::ssize(values); from += size++) {
            int to = std::min(from + size, static_cast<int>(values.size()));
            if ((to - from) % 2 == 0) std::reverse(values.begin() + from, values.begin() + to);
        }
        int i = 0;
        for (ListNode* n = head; n != nullptr; n = n->next) n->val = values[i++];
        return head;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  a = a.slice(); A.step('Copy the values into an array.', A.arr('values', a)); for (let f = 0, s = 1; f < a.length; f += s++) { const t = Math.min(f + s, a.length), ev = (t - f) % 2 === 0; if (ev) a.splice(f, t - f, ...a.slice(f, t).reverse()); A.step(`Positions ${f} to ${t - 1}, length ${t - f}: ${ev ? 'reversed' : 'unchanged'}.`, A.arr('values', a, { range: [f, t - 1], hl: ev ? Object.fromEntries([...Array(t - f).keys()].map(i => [f + i, 'ok'])) : {} })); } A.step('Write the values back into the nodes.', A.list('Result', a));
}
A.scenario('Complete groups', '10 nodes', () => run([5, 2, 6, 3, 9, 1, 7, 3, 8, 4]));
""",
        ),
        dict(
            name='Count each group, then reverse it',
            idea='Measure the real length of a group first; the last one may be shorter than planned.',
            approach=r"""
**Two steps per group.** From the last node of the previous group, count up to `size` nodes. If the count is odd, walk over them. If it is even, move each node of the group behind the previous group's end, one by one, which reverses the group in place.

* Time: **O(n)** — each node is counted once and moved once.
* Space: **O(1)**
""",
            code=r"""
class ReverseEvenLengthGroups {
public:
    ListNode* reverseEvenLengthGroups(ListNode* head) {
        ListNode* end = head;  // last node of the finished part
        for (int size = 2; end->next != nullptr; ++size) {
            int count = 0;
            ListNode* last = end;
            while (count < size && last->next != nullptr) {
                last = last->next;
                ++count;
            }
            if (count % 2 == 0) {
                ListNode* first = end->next;
                for (int k = 1; k < count; ++k) {
                    // move the node after first to the front
                    ListNode* moved = first->next;
                    first->next = moved->next;
                    moved->next = end->next;
                    end->next = moved;
                }
                last = first;
            }
            end = last;
        }
        return head;
    }
};
""",
            trace=r"""
function run(a) {
  a = a.slice(); let e = 0; A.step('The first group has one node and never changes.', A.list('list', a, { hl: { 0: 'ok' } })); for (let s = 2; e < a.length - 1; s++) { const c = Math.min(s, a.length - 1 - e), H = k => Object.fromEntries([...Array(c).keys()].map(i => [e + 1 + i, k])); A.step(`Group of ${s}: ${c < s ? `only ${c} node${c > 1 ? 's are' : ' is'} left` : `${c} nodes`}. ${c % 2 ? 'Odd: keep the order.' : 'Even: reverse it.'}`, A.list('list', a, { hl: H('cur') })); if (c % 2 === 0) { a.splice(e + 1, c, ...a.slice(e + 1, e + 1 + c).reverse()); A.step('Reversed.', A.list('list', a, { hl: H('ok') })); } e += c; } A.step('All groups are done.', A.list('Result', a));
}
A.scenario('Complete groups', '10 nodes', () => run([5, 2, 6, 3, 9, 1, 7, 3, 8, 4]));
A.scenario('Short last group', '5 nodes', () => run([1, 1, 0, 6, 5]));
""",
        ),
    ],
)
