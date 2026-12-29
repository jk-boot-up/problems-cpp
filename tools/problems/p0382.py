"""382. Linked List Random Node"""

PROBLEM = dict(
    num=382,
    slug='linked-list-random-node',
    title='Linked List Random Node',
    diff='Medium',
    topic='Randomized',
    spec=r"""
Given a singly linked list, implement `getRandom()` returning the value of a node chosen uniformly at random. Each node must be equally
likely.

* `LinkedListRandomNode(ListNode* head)`
* `int getRandom()`

**Example**
```
list [1,2,3]: getRandom() returns 1, 2 or 3, each with probability 1/3
```

**Constraints**
* `1 <= n <= 10^4`; up to `10^4` calls
* Follow-up: what if the list is huge and its length unknown? Use O(1) extra space.
""",
    test=r"""
TEST(singleNode) { expectEqual(5, LinkedListRandomNode(ListNode::of({5})).getRandom()); }

TEST(roughlyUniform) {
    LinkedListRandomNode solution(ListNode::of({1, 2, 3, 4}), std::mt19937(42));
    std::vector<int> seen(5);
    const int draws = 40'000;
    for (int i = 0; i < draws; ++i) ++seen[solution.getRandom()];
    for (int v = 1; v <= 4; ++v) expectNear(draws / 4.0, seen[v], draws * 0.02);
}
""",
    versions=[
        dict(
            name='Copy into an array',
            idea='Store the values once; each call picks a random index.',
            approach=r"""
**Array.** Copy the values into a list in the constructor. `getRandom` returns a uniformly random index's value.

* Time: **O(1)** — per call, after O(n) setup.
* Space: **O(n)** — the copy.
""",
            code=r"""
class LinkedListRandomNode {
    std::vector<int> values;
    std::mt19937 rnd;

public:
    explicit LinkedListRandomNode(ListNode* head, std::mt19937 rnd = std::mt19937(std::random_device{}())) : rnd(rnd) {
        for (ListNode* n = head; n != nullptr; n = n->next) values.push_back(n->val);
    }

    int getRandom() { return values[std::uniform_int_distribution<std::size_t>(0, values.size() - 1)(rnd)]; }
};
""",
            tc='1',
            sc='n',
            trace=r"""
function run(vals) {
  A.step('Copy the list into an array once.', A.list('list', vals), A.arr('array', vals));
  [3, 0, 4, 1].forEach(i => A.step(`getRandom(): random index ${i} → ${vals[i]}.`, A.arr('array', vals, { hl: { [i]: 'ok' } })));
  A.step('Each call is O(1), but the copy costs O(n) memory.', A.vars({ stored: vals.length }));
}
A.scenario('Five nodes', '[10,20,30,40,50]', () => run([10, 20, 30, 40, 50]));
""",
        ),
        dict(
            name='Reservoir sampling',
            idea='Reservoir sampling: keep the i-th node with probability 1/i and every node ends up equally likely.',
            approach=r"""
**Reservoir of size one.** Walk the list. At the `i`-th node (1-based), replace the current pick with probability `1/i`. Node `i` is
picked at step `i` with probability `1/i` and then survives every later step `j` with probability `(j-1)/j`; the product telescopes to
`1/n`. No length, no copy.

* Time: **O(n)** — per call.
* Space: **O(1)**.
""",
            code=r"""
class LinkedListRandomNode {
    ListNode* head;
    std::mt19937 rnd;

public:
    explicit LinkedListRandomNode(ListNode* head, std::mt19937 rnd = std::mt19937(std::random_device{}()))
        : head(head), rnd(rnd) {}

    int getRandom() {
        int pick = head->val, i = 1;
        for (ListNode* n = head->next; n != nullptr; n = n->next) {
            ++i;
            if (std::uniform_int_distribution<int>(0, i - 1)(rnd) == 0) pick = n->val;
        }
        return pick;
    }
};
""",
            trace=r"""
function run(vals) {
  let seed = 7; const rand = k => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed % k; };
  A.step('Walk the list once. Node i replaces the current pick with probability 1/i.', A.list('list', vals));
  let pick = vals[0];
  A.step(`Node 1 (${vals[0]}) is kept with probability 1/1.`, A.list('list', vals, { hl: { 0: 'ok' }, ptr: { 0: 'i=1' } }), A.vars({ pick }));
  for (let i = 2; i <= vals.length; i++) {
    const r = rand(i), take = r === 0; if (take) pick = vals[i - 1];
    A.step(`Node ${i} (${vals[i - 1]}): replace with probability 1/${i}. Draw ${r} of 0..${i - 1} → ${take ? 'replace' : 'keep'}.`, A.list('list', vals, { hl: { [i - 1]: take ? 'ok' : 'cur', [vals.indexOf(pick)]: 'ok' }, ptr: { [i - 1]: `i=${i}` } }), A.vars({ pick, 'P(keep node i to the end)': `1/${i} × … = 1/${vals.length}` }));
  }
  A.step(`Returned ${pick}. Over many calls, every node comes out ${1}/${vals.length} of the time.`, A.text('Result', pick, 'ok'));
}
A.scenario('Five nodes', '[10,20,30,40,50]', () => run([10, 20, 30, 40, 50]));
""",
        ),
    ],
)
