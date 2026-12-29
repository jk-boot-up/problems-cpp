"""287. Find the Duplicate Number"""

PROBLEM = dict(
    num=287,
    slug='find-the-duplicate-number',
    title='Find the Duplicate Number',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
`nums` has `n + 1` integers, each in `[1, n]`. Exactly one value is repeated (possibly many times). Return it without modifying the
array and using O(1) extra space.

**Example**
```
[1,3,4,2,2] → 2,   [3,1,3,4,2] → 3,   [3,3,3,3,3] → 3
```

**Constraints**
* `1 <= n <= 10^5`
""",
    test=r"""
static FindDuplicate solution;

TEST(examples) {
    expectEqual(2, solution.findDuplicate({1, 3, 4, 2, 2}));
    expectEqual(3, solution.findDuplicate({3, 1, 3, 4, 2}));
    expectEqual(3, solution.findDuplicate({3, 3, 3, 3, 3}));
}
""",
    versions=[
        dict(
            name='Seen set',
            idea='Remember every value; the first one seen twice is the duplicate.',
            approach=r"""
**`MyHashSet`.** Simple, but uses O(n) memory, which the problem forbids.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the set.
""",
            code=r"""
class FindDuplicate {
public:
    int findDuplicate(const std::vector<int>& nums) {
        MyHashSet<int> seen;
        for (int x : nums) {
            if (!seen.insert(x)) return x;
        }
        throw std::invalid_argument("No duplicate");
    }
};
""",
            trace=r"""
function run(a) {
  const s = new Set();
  for (let i = 0; i < a.length; i++) { if (s.has(a[i])) { A.step(`${a[i]} was seen before: duplicate.`, A.arr('nums', a, { hl: { [i]: 'bad' } }), A.hashTable('seen', s, { hl: a[i] }), A.text('Result', a[i], 'ok')); return; } s.add(a[i]); A.step(`Remember ${a[i]}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.hashTable('seen', s)); }
}
A.scenario('Classic', 'nums = [1,3,4,2,2]', () => run([1, 3, 4, 2, 2]));
""",
        ),
        dict(
            name='Floyd cycle detection',
            idea='Treat i → nums[i] as a linked list; the duplicate is where the cycle begins (Floyd).',
            approach=r"""
**Cycle entrance.** Follow `x → nums[x]` from 0. Two indices point to the duplicate value, so the path forms a cycle whose entrance
is the duplicate. Phase 1: slow (1 step) and fast (2 steps) meet inside the cycle. Phase 2: restart one pointer at 0 and move both one
step at a time; they meet at the entrance.

* Time: **O(n)** — both phases are linear.
* Space: **O(1)** — two indices.
""",
            code=r"""
class FindDuplicate {
public:
    int findDuplicate(const std::vector<int>& nums) {
        int slow = nums[0], fast = nums[nums[0]];
        while (slow != fast) {
            slow = nums[slow];
            fast = nums[nums[fast]];
        }
        slow = 0;
        while (slow != fast) {
            slow = nums[slow];
            fast = nums[fast];
        }
        return slow;
    }
};
""",
            trace=r"""
function run(a) {
  const nodes = a.map((_, i) => ({ id: i, label: i })), edges = a.map((v, i) => [i, v]);
  let slow = a[0], fast = a[a[0]];
  A.step('Draw an arrow from each index i to nums[i]. Two arrows point at the duplicate value, which creates a cycle.', A.graph('i → nums[i]', nodes, edges, { directed: true }), A.arr('nums', a));
  while (slow !== fast) { slow = a[slow]; fast = a[a[fast]]; A.step(`Phase 1: slow → ${slow}, fast → ${fast}.`, A.graph('i → nums[i]', nodes, edges, { directed: true, hl: { [slow]: 'cur', [fast]: 'alt' } })); }
  A.step(`They meet at ${slow}, inside the cycle. Phase 2: restart slow at 0; move both one step at a time.`, A.graph('i → nums[i]', nodes, edges, { directed: true, hl: { [slow]: 'sel' } }));
  slow = 0;
  while (slow !== fast) { slow = a[slow]; fast = a[fast]; A.step(`slow → ${slow}, fast → ${fast}.`, A.graph('i → nums[i]', nodes, edges, { directed: true, hl: { [slow]: 'cur', [fast]: 'alt' } })); }
  A.step(`They meet at ${slow}, the entrance of the cycle: the duplicate.`, A.graph('i → nums[i]', nodes, edges, { directed: true, hl: { [slow]: 'ok' } }), A.text('Result', slow, 'ok'));
}
A.scenario('Classic', 'nums = [1,3,4,2,2]', () => run([1, 3, 4, 2, 2]));
A.scenario('Another', 'nums = [3,1,3,4,2]', () => run([3, 1, 3, 4, 2]));
""",
        ),
    ],
)
