"""1019. Next Greater Node In Linked List"""

PROBLEM = dict(
    num=1019,
    slug='next-greater-node-in-linked-list',
    title='Next Greater Node In Linked List',
    diff='Medium',
    topic='Monotonic Stack',
    spec=r"""
For each node of a linked list, find the value of the first later node with a strictly larger value, or 0.

**Example**
```
[2,1,5]     → [5,5,0]
[2,7,4,3,5] → [7,0,5,5,0]
```

**Constraints**
* up to `10^4` nodes
""",
    test=r"""
static NextLargerNodes solution;

TEST(examples) {
    expectEqual({5, 5, 0}, solution.nextLargerNodes(ListNode::of({2, 1, 5})));
    expectEqual({7, 0, 5, 5, 0}, solution.nextLargerNodes(ListNode::of({2, 7, 4, 3, 5})));
    expectEqual({0, 0}, solution.nextLargerNodes(ListNode::of({3, 3})));
}
""",
    versions=[
        dict(
            name='Search ahead from each node',
            idea='For every node, follow the list until a larger value appears.',
            approach=r"""
**Two pointers.** Only the list itself is used. The first pass measures the length for the result.

* Time: **O(n²)** — a falling list is searched to the end each time.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class NextLargerNodes {
public:
    std::vector<int> nextLargerNodes(ListNode* head) {
        int n = 0;
        for (ListNode* a = head; a != nullptr; a = a->next) ++n;
        std::vector<int> answer(n);
        int i = 0;
        for (ListNode* a = head; a != nullptr; a = a->next, ++i) {
            ListNode* b = a->next;
            while (b != nullptr && b->val <= a->val) b = b->next;
            if (b != nullptr) answer[i] = b->val;
        }
        return answer;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(v) {
  const R = v.map(() => 0); A.step('Search from each node.', A.list('list', v)); v.forEach((x, i) => { let j = i + 1; while (j < v.length && v[j] <= x) j++; if (j < v.length) R[i] = v[j]; const h = { [i]: 'cur' }; for (let k = i + 1; k < j; k++) h[k] = 'bad'; if (j < v.length) h[j] = 'ok'; A.step(j < v.length ? `After ${x}, the first larger value is ${v[j]}.` : `After ${x}, nothing larger follows.`, A.list('list', v, { hl: h }), A.arr('answer', R, { hl: { [i]: 'ok' } })); }); A.step('Done.', A.arr('Result', R));
}
A.scenario('Falling, then a peak', '[9,6,4,8,1]', () => run([9, 6, 4, 8, 1]));
""",
        ),
        dict(
            name='Waiting nodes on a stack',
            idea='Nodes without an answer wait on the stack; a larger value answers all smaller ones on top.',
            approach=r"""
**Falling stack.** Copy the list into an array list for access by index. The waiting values on the stack fall from bottom to top. Each new value pops all smaller ones and becomes their answer, then it waits itself.

* Time: **O(n)** — each index is pushed and popped at most once.
* Space: **O(n)** — values and stack.
""",
            code=r"""
class NextLargerNodes {
public:
    std::vector<int> nextLargerNodes(ListNode* head) {
        std::vector<int> values;
        for (ListNode* n = head; n != nullptr; n = n->next) values.push_back(n->val);
        std::vector<int> answer(values.size());
        std::stack<int> waiting;
        for (int i = 0; i < std::ssize(answer); ++i) {
            while (!waiting.empty() && values[waiting.top()] < values[i]) {
                answer[waiting.top()] = values[i];
                waiting.pop();
            }
            waiting.push(i);
        }
        return answer;
    }
};
""",
            trace=r"""
function run(v) {
  const R = v.map(() => 0), S = []; A.step('Nobody waits yet.', A.list('list', v), A.arr('answer', R)); v.forEach((x, i) => { const P = []; while (S.length && v[S.at(-1)] < x) { const j = S.pop(); R[j] = x; P.push(j); } S.push(i); A.step(P.length ? `${x} is larger than ${P.map(j => v[j]).join(', ')}: answer them.` : `${x} answers nobody and waits.`, A.list('list', v, { hl: { ...Object.fromEntries(P.map(j => [j, 'ok'])), [i]: 'cur' } }), A.arr('answer', R, { hl: Object.fromEntries(P.map(j => [j, 'ok'])) }), A.stack('waiting', S.map(j => v[j]))); }); A.step('Whoever still waits gets 0.', A.arr('Result', R));
}
A.scenario('Several answers at once', '[2,7,4,3,5]', () => run([2, 7, 4, 3, 5]));
A.scenario('Falling, then a peak', '[9,6,4,8,1]', () => run([9, 6, 4, 8, 1]));
""",
        ),
    ],
)
