"""496. Next Greater Element I"""

PROBLEM = dict(
    num=496,
    slug='next-greater-element-i',
    title='Next Greater Element I',
    diff='Easy',
    topic='Stack',
    spec=r"""
`nums1` is a subset of `nums2` (all values distinct). For each `x` in `nums1`, find the first value to the right of `x` in `nums2` that is
greater than `x`, or `-1`.

**Example**
```
nums1 = [4,1,2], nums2 = [1,3,4,2] → [-1,3,-1]
nums1 = [2,4],   nums2 = [1,2,3,4] → [3,-1]
```

**Constraints**
* `1 <= nums1.length <= nums2.length <= 1000`
""",
    test=r"""
static NextGreaterElementI solution;

TEST(examples) {
    expectEqual({-1, 3, -1}, solution.nextGreaterElement({4, 1, 2}, {1, 3, 4, 2}));
    expectEqual({3, -1}, solution.nextGreaterElement({2, 4}, {1, 2, 3, 4}));
}
""",
    versions=[
        dict(
            name='Search and look right',
            idea='Find each number in nums2 and go right until a larger one appears.',
            approach=r"""
**Brute force.** Two loops in a row: first find the position, then the next larger number.

* Time: **O(m · n)** — one pass over `nums2` per number.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class NextGreaterElementI {
public:
    std::vector<int> nextGreaterElement(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        std::vector<int> out(nums1.size());
        for (int i = 0; i < std::ssize(nums1); ++i) {
            int j = 0;
            while (nums2[j] != nums1[i]) ++j;
            while (j < std::ssize(nums2) && nums2[j] <= nums1[i]) ++j;
            out[i] = j < std::ssize(nums2) ? nums2[j] : -1;
        }
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, b) {
  const R = a.map(() => ''); A.step('Find each number in nums2 first.', A.arr('nums1', a), A.arr('nums2', b)); a.forEach((x, i) => { const p = b.indexOf(x); let j = p; while (j < b.length && b[j] <= x) j++; const f = j < b.length; R[i] = f ? b[j] : -1; A.step(`${x} is at ${p}.`, A.arr('nums1', a, { hl: { [i]: 'cur' } }), A.arr('nums2', b, { hl: { [p]: 'cur' } })); A.step(f ? `The next larger number is ${b[j]}.` : 'No larger number follows.', A.arr('nums2', b, { range: [p, Math.min(j, b.length - 1)], hl: { [p]: 'cur', ...(f ? { [j]: 'ok' } : {}) } }), A.arr('result', R, { hl: { [i]: f ? 'ok' : 'bad' } })); }); A.step('Done.', A.arr('Result', R));
}
A.scenario('Three questions', '[4,1,2] in [1,3,4,2]', () => run([4, 1, 2], [1, 3, 4, 2]));
""",
        ),
        dict(
            name='Monotonic stack + hash map',
            idea="A decreasing stack over nums2 finds every element's next greater value; a hash map answers the queries from nums1.",
            approach=r"""
**One stack pass.** Scan `nums2`; while the current value is larger than the stack top, the top's next greater value is the current one:
record it in a `MyHashMap`. Then answer `nums1` from the map (default -1).

* Time: **O(m + n)** — each value is pushed and popped once.
* Space: **O(n)** — the stack and map.
""",
            code=r"""
class NextGreaterElementI {
public:
    std::vector<int> nextGreaterElement(const std::vector<int>& nums1, const std::vector<int>& nums2) {
        MyHashMap<int, int> next;
        std::stack<int> stack;
        for (int x : nums2) {
            while (!stack.empty() && stack.top() < x) {
                next[stack.top()] = x;
                stack.pop();
            }
            stack.push(x);
        }
        std::vector<int> out(nums1.size());
        for (int i = 0; i < std::ssize(nums1); ++i) out[i] = next.getOrDefault(nums1[i], -1);
        return out;
    }
};
""",
            trace=r"""
function run(n1, n2) {
  const st = [], next = new Map();
  n2.forEach((x, i) => { const res = []; while (st.length && st[st.length - 1] < x) { const t = st.pop(); next.set(t, x); res.push(t); } st.push(x); A.step(res.length ? `${x} is the next greater value for ${res.join(', ')}.` : `${x}: nothing on the stack is smaller.`, A.arr('nums2', n2, { hl: { [i]: 'cur' } }), A.stack('waiting', st), A.hashTable('next greater', next)); });
  const out = n1.map(x => (next.has(x) ? next.get(x) : -1));
  A.step(`Answer each query from the map: [${out}].`, A.arr('nums1', n1), A.arr('answer', out), A.text('Result', JSON.stringify(out), 'ok'));
}
A.scenario('Classic', 'nums1 = [4,1,2], nums2 = [1,3,4,2]', () => run([4, 1, 2], [1, 3, 4, 2]));
""",
        ),
    ],
)
