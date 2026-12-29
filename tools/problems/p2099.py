"""2099. Find Subsequence of Length K With the Largest Sum"""

PROBLEM = dict(
    num=2099,
    slug='find-subsequence-of-length-k-with-the-largest-sum',
    title='Find Subsequence of Length K With the Largest Sum',
    diff='Easy',
    topic='Heap',
    spec=r"""
Return any subsequence of length `k` with the largest sum. The elements must keep their original order.

**Example**
```
[2,1,3,3], k = 2   → [3,3]
[-1,-2,3,4], k = 3 → [-1,3,4]
```

**Constraints**
* `1 <= k <= nums.length <= 1000`
""",
    test=r"""
static LargestSumSubsequence solution;

static void check(int sum, const std::vector<int>& nums, int k) {
    std::vector<int> out = solution.maxSubsequence(nums, k);
    expectEqual(k, std::ssize(out));
    int at = 0, total = 0;
    for (int x : nums)
        if (at < k && out[at] == x) total += out[at++];
    expectEqual(k, at);
    expectEqual(sum, total);
}

TEST(examples) {
    check(6, {2, 1, 3, 3}, 2);
    check(6, {-1, -2, 3, 4}, 3);
    check(7, {3, 4, 3, 3}, 2);
    check(-1, {-1}, 1);
}
""",
    versions=[
        dict(
            name='Remove the smallest repeatedly',
            idea='Delete the smallest element until k are left.',
            approach=r"""
**Simple and in order.** Deleting from a list keeps the order of the others, so no sorting is needed at the end.

* Time: **O(n · (n - k))** — a scan and a deletion per removed element.
* Space: **O(n)** — the list.
""",
            code=r"""
class LargestSumSubsequence {
public:
    std::vector<int> maxSubsequence(const std::vector<int>& nums, int k) {
        std::vector<int> list = nums;
        while (std::ssize(list) > k) list.erase(std::min_element(list.begin(), list.end()));
        return list;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, k) {
  const l = a.slice(); A.step(`Remove elements until ${k} are left.`, A.arr('list', l)); while (l.length > k) { const m = Math.min(...l), i = l.indexOf(m); A.step(`The smallest is ${m}.`, A.arr('list', l, { hl: { [i]: 'bad' } })); l.splice(i, 1); A.step(`${l.length} are left.`, A.arr('list', l)); } A.step(`Sum ${l.reduce((x, y) => x + y)}.`, A.arr('Result', l));
}
A.scenario('Three elements', 'k = 3', () => run([4, -2, 7, 1, 5, 3], 3));
""",
        ),
        dict(
            name='Heap with the k largest',
            idea='Keep the k largest elements with their indices, then restore the original order.',
            approach=r"""
**Min-heap of indices.** Add each index to a heap ordered by value; when it holds more than `k`, remove the smallest. Sort the remaining indices and read off the values.

* Time: **O(n log k)** — one heap operation per element.
* Space: **O(k)** — the heap.
""",
            code=r"""
class LargestSumSubsequence {
public:
    std::vector<int> maxSubsequence(const std::vector<int>& nums, int k) {
        auto larger = [&](int a, int b) { return nums[a] > nums[b]; };
        std::priority_queue<int, std::vector<int>, decltype(larger)> heap(larger);  // index of the smallest on top
        for (int i = 0; i < std::ssize(nums); ++i) {
            heap.push(i);
            if (std::ssize(heap) > k) heap.pop();
        }
        std::vector<int> kept;
        for (; !heap.empty(); heap.pop()) kept.push_back(heap.top());
        std::sort(kept.begin(), kept.end());  // back to the original order
        std::vector<int> out;
        for (int i : kept) out.push_back(nums[i]);
        return out;
    }
};
""",
            trace=r"""
function run(a, k) {
  const h = []; A.step(`Keep the ${k} largest elements in a min-heap.`, A.arr('nums', a)); a.forEach((x, i) => { h.push(i); h.sort((p, q) => a[p] - a[q]); const d = h.length > k ? h.shift() : null; A.step(`Add ${x}${d !== null ? ` and remove the smallest, ${a[d]}` : ''}.`, A.arr('nums', a, { hl: { ...Object.fromEntries(h.map(j => [j, 'ok'])), ...(d !== null ? { [d]: 'bad' } : {}) } }), A.arr('heap (value at index)', h.map(j => `${a[j]} at ${j}`), { noIdx: true })); }); h.sort((p, q) => p - q); A.step('Sort the indices to restore the order.', A.arr('nums', a, { hl: Object.fromEntries(h.map(j => [j, 'ok'])) })); A.step(`Sum ${h.reduce((s, j) => s + a[j], 0)}.`, A.arr('Result', h.map(j => a[j])));
}
A.scenario('Three elements', 'k = 3', () => run([4, -2, 7, 1, 5, 3], 3));
A.scenario('Equal values', 'k = 2', () => run([2, 1, 3, 3], 2));
""",
        ),
    ],
)
