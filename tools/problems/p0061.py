"""61. Rotate List"""

PROBLEM = dict(
    num=61,
    slug='rotate-list',
    title='Rotate List',
    diff='Medium',
    topic='Linked List',
    spec=r"""
Rotate a linked list to the right by `k` places and return the new head.

**Example 1**
```
Input:  1 → 2 → 3 → 4 → 5, k = 2
Output: 4 → 5 → 1 → 2 → 3
```

**Example 2**
```
Input:  0 → 1 → 2, k = 4
Output: 2 → 0 → 1
```

**Constraints**
* `0 <= n <= 500`; `0 <= k <= 2 * 10^9`
""",
    test=r"""
static RotateList solution;

TEST(byTwo) { expectEqual({4, 5, 1, 2, 3}, ListNode::toArray(solution.rotateRight(ListNode::of({1, 2, 3, 4, 5}), 2))); }

TEST(kLargerThanLength) { expectEqual({2, 0, 1}, ListNode::toArray(solution.rotateRight(ListNode::of({0, 1, 2}), 4))); }

TEST(empty) { expectTrue(solution.rotateRight(nullptr, 3) == nullptr); }
""",
    versions=[
        dict(
            name='One step at a time',
            idea='Bring the last node to the front, k times.',
            approach=r"""
**Simulation.** One rotation needs a walk to the second-last node. After `n` rotations, the list is as before, so only `k % n` are needed.

* Time: **O(n²)** — up to `n - 1` rotations with one pass each.
* Space: **O(1)**
""",
            code=r"""
class RotateList {
public:
    ListNode* rotateRight(ListNode* head, int k) {
        if (head == nullptr || head->next == nullptr) return head;
        int n = 0;
        for (ListNode* node = head; node != nullptr; node = node->next) ++n;
        for (int round = k % n; round > 0; --round) {
            ListNode* beforeLast = head;
            while (beforeLast->next->next != nullptr) beforeLast = beforeLast->next;
            ListNode* last = beforeLast->next;
            beforeLast->next = nullptr;
            last->next = head;
            head = last;
        }
        return head;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(L, k) {
  const n = L.length, m = k % n; A.step(`${n} nodes: ${k} rotation${k > 1 ? 's' : ''} ${m === k ? 'are needed' : `are the same as ${m}`}.`, A.list('list', L)); for (let r = 1; r <= m; r++) { A.step(`Rotation ${r}: walk to ${L[n - 2]}, before the last node.`, A.list('list', L, { hl: { [n - 2]: 'cur', [n - 1]: 'sel' } })); L = [L[n - 1], ...L.slice(0, -1)]; A.step(`${L[0]} becomes the new head.`, A.list('list', L, { hl: { 0: 'ok' } })); } A.step('Done.', A.list('Result', L));
}
A.scenario('Two rotations', 'k = 2', () => run([1, 2, 3, 4, 5], 2));
A.scenario('More rotations than nodes', 'k = 4', () => run([0, 1, 2], 4));
""",
        ),
        dict(
            name='Ring and cut',
            idea='Close the list into a ring, then cut it n − k mod n nodes after the old head.',
            approach=r"""
**Ring.** Find the length `n` and the tail; link the tail to the head. The new tail is `n - k % n - 1` steps from the old head; the new
head is the node after it. Break the ring there.

* Time: **O(n)** — at most two passes.
* Space: **O(1)** — pointers only.
""",
            code=r"""
class RotateList {
public:
    ListNode* rotateRight(ListNode* head, int k) {
        if (head == nullptr || head->next == nullptr) return head;
        int n = 1;
        ListNode* tail = head;
        while (tail->next != nullptr) {
            tail = tail->next;
            ++n;
        }
        tail->next = head;
        ListNode* newTail = head;
        for (int i = 0; i < n - k % n - 1; ++i) newTail = newTail->next;
        ListNode* newHead = newTail->next;
        newTail->next = nullptr;
        return newHead;
    }
};
""",
            trace=r"""
function run(a, k) {
  const n = a.length, cut = n - (k % n) - 1;
  A.step(`Find the length (${n}) and the tail (${a[n - 1]}). Link the tail back to the head to make a ring.`, A.list('list', a, { ptr: [[0, 'head'], [n - 1, 'tail']], note: `back to ${a[0]}` }));
  A.step(`Rotating by ${k} is the same as rotating by ${k} mod ${n} = ${k % n}. The new tail is ${cut} step${cut === 1 ? '' : 's'} from the head: ${a[cut]}.`, A.list('list', a, { ptr: [[cut, 'new tail'], [(cut + 1) % n, 'new head']], hl: { [cut]: 'bad', [(cut + 1) % n]: 'ok' }, note: `back to ${a[0]}` }));
  const out = a.slice(cut + 1).concat(a.slice(0, cut + 1));
  A.step(`Break the ring after ${a[cut]}. The list now starts at ${out[0]}.`, A.list('list', out, { hl: { 0: 'ok' } }), A.text('Result', out.join(' → '), 'ok'));
}
A.scenario('k = 2', '1→2→3→4→5', () => run([1, 2, 3, 4, 5], 2));
A.scenario('k larger than n', '0→1→2, k = 4', () => run([0, 1, 2], 4));
""",
        ),
    ],
)
