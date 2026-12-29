"""1669. Merge In Between Linked Lists"""

PROBLEM = dict(
    num=1669,
    slug='merge-in-between-linked-lists',
    title='Merge In Between Linked Lists',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Remove the nodes from position `a` to `b` (0-based) of `list1` and put `list2` in their place.

**Example**
```
[10,1,13,6,9,5], a = 3, b = 4, [1000000,1000001,1000002] → [10,1,13,1000000,1000001,1000002,5]
```

**Constraints**
* `1 <= a <= b < list1.length - 1`
""",
    test=r"""
static MergeInBetween solution;

TEST(examples) {
    expectEqual({10, 1, 13, 1000000, 1000001, 1000002, 5},
                ListNode::toArray(solution.mergeInBetween(ListNode::of({10, 1, 13, 6, 9, 5}), 3, 4,
                                                          ListNode::of({1000000, 1000001, 1000002}))));
    expectEqual({0, 1, 70, 71, 72, 6}, ListNode::toArray(solution.mergeInBetween(ListNode::of({0, 1, 2, 3, 4, 5, 6}), 2,
                                                                                 5, ListNode::of({70, 71, 72}))));
    expectEqual({1, 9, 3},
                ListNode::toArray(solution.mergeInBetween(ListNode::of({1, 2, 3}), 1, 1, ListNode::of({9}))));
}
""",
    versions=[
        dict(
            name='Rebuild from arrays',
            idea='Copy both lists into one array and build a new list.',
            approach=r"""
**Collect the values.** Take the first `a` values of `list1`, all of `list2`, then the rest of `list1`. This needs extra memory and creates new nodes.

* Time: **O(n + m)** — every value once.
* Space: **O(n + m)** — the collected values.
""",
            code=r"""
class MergeInBetween {
public:
    ListNode* mergeInBetween(ListNode* list1, int a, int b, ListNode* list2) {
        std::vector<int> values;
        int i = 0;
        for (ListNode* n = list1; n != nullptr; n = n->next, ++i) {
            if (i == a)
                for (ListNode* m = list2; m != nullptr; m = m->next) values.push_back(m->val);
            if (i < a || i > b) values.push_back(n->val);
        }
        ListNode* head = nullptr;
        for (int k = std::ssize(values) - 1; k >= 0; --k) {
            ListNode* n = new ListNode(values[k]);
            n->next = head;
            head = n;
        }
        return head;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(l, a, b, m) {
  const v = []; A.step('Collect the values in their new order.', A.list('list1', l), A.list('list2', m)); l.forEach((x, i) => { let s; if (i === a) { v.push(...m); s = `Position ${i}: first insert all of list2, then skip ${x}.`; } else if (i > a && i <= b) s = `Position ${i} is removed.`; else { v.push(x); s = `Keep ${x}.`; } A.step(s, A.list('list1', l, { hl: { [i]: i >= a && i <= b ? 'bad' : 'ok' } }), A.arr('values', v)); }); A.step('Build a new list from the values.', A.list('Result', v));
}
A.scenario('Replace two nodes', 'a = 3, b = 4', () => run([10, 1, 13, 6, 9, 5], 3, 4, [70, 71, 72]));
""",
        ),
        dict(
            name='Relink two borders',
            idea='Find the node before position a and the node after position b, and hang the second list between them.',
            approach=r"""
**Two links change.** Walk to node `a - 1`, then on to node `b + 1`. Link the first to the head of `list2` and the tail of `list2` to the second.

* Time: **O(n + m)** — walking to `b` and to the end of `list2`.
* Space: **O(1)**
""",
            code=r"""
class MergeInBetween {
public:
    ListNode* mergeInBetween(ListNode* list1, int a, int b, ListNode* list2) {
        ListNode* before = list1;
        for (int i = 1; i < a; ++i) before = before->next;
        ListNode* after = before;
        for (int i = a - 1; i <= b; ++i) after = after->next;
        before->next = list2;
        ListNode* tail = list2;
        while (tail->next != nullptr) tail = tail->next;
        tail->next = after;
        return list1;
    }
};
""",
            trace=r"""
function run(l, a, b, m) {
  A.step(`Replace positions ${a} to ${b}.`, A.list('list1', l), A.list('list2', m)); A.step(`The last node to keep is at ${a - 1}: ${l[a - 1]}.`, A.list('list1', l, { hl: { [a - 1]: 'ok' } })); A.step(`Walk on to position ${b + 1}: ${l[b + 1]}.`, A.list('list1', l, { hl: { [a - 1]: 'ok', ...Object.fromEntries(l.map((_, i) => [i, i]).filter(([i]) => i >= a && i <= b).map(([i]) => [i, 'bad'])), [b + 1]: 'ok' } })); A.step(`Link ${l[a - 1]} to ${m[0]}, the head of list2.`, A.list('new list', [...l.slice(0, a), ...m], { hl: { [a - 1]: 'ok', [a]: 'ok' } })); const r = [...l.slice(0, a), ...m, ...l.slice(b + 1)]; A.step(`Link ${m.at(-1)}, its tail, to ${l[b + 1]}.`, A.list('new list', r, { hl: { [a + m.length - 1]: 'ok', [a + m.length]: 'ok' } })); A.step('Done.', A.list('Result', r));
}
A.scenario('Replace two nodes', 'a = 3, b = 4', () => run([10, 1, 13, 6, 9, 5], 3, 4, [70, 71, 72]));
A.scenario('Replace four nodes', 'a = 1, b = 4', () => run([0, 1, 2, 3, 4, 5], 1, 4, [8, 9]));
""",
        ),
    ],
)
