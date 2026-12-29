"""347. Top K Frequent Elements"""

PROBLEM = dict(
    num=347,
    slug='top-k-frequent-elements',
    title='Top K Frequent Elements',
    diff='Medium',
    topic='Arrays & Hashing',
    spec=r"""
Return the `k` most frequent elements of `nums`, in any order. The answer is guaranteed to be unique.

**Example**
```
nums = [1,1,1,2,2,3], k = 2 → [1,2]
nums = [1], k = 1            → [1]
```

**Constraints**
* `1 <= nums.length <= 10^5`; `1 <= k <=` number of distinct values

**Follow-up:** better than O(n log n).
""",
    test=r"""
static TopKFrequent solution;

static std::set<int> set(const std::vector<int>& a) {
    std::set<int> s;
    for (int x : a) s.insert(x);
    return s;
}

TEST(examples) {
    expectEqual(std::set<int>{1, 2}, set(solution.topKFrequent({1, 1, 1, 2, 2, 3}, 2)));
    expectEqual(std::set<int>{1}, set(solution.topKFrequent({1}, 1)));
}

TEST(negatives) { expectEqual(std::set<int>{-1, 2}, set(solution.topKFrequent({4, -1, -1, 2, -1, 2, 3}, 2))); }
""",
    versions=[
        dict(
            name='Counting + min-heap of size k',
            idea='Keep the k most frequent values in a min-heap ordered by count.',
            approach=r"""
**Heap.** Count with `MyHashMap`, then push `(value, count)` into a min-heap by count, popping whenever it holds more than `k`.

* Time: **O(n log k)** — each distinct value enters a heap of size k.
* Space: **O(n)** — the map (plus the heap).
""",
            code=r"""
class TopKFrequent {
public:
    std::vector<int> topKFrequent(const std::vector<int>& nums, int k) {
        MyHashMap<int, int> count;
        for (int x : nums) ++count[x];
        auto heapOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[1] > b[1]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        for (const auto& e : count) {
            heap.push({e.key, e.value});
            if (std::ssize(heap) > k) heap.pop();
        }
        std::vector<int> out(k);
        for (int i = 0; i < k; ++i) {
            out[i] = heap.top()[0];
            heap.pop();
        }
        return out;
    }
};
""",
            tc='nlogn',
            trace=r"""
function run(a, k) {
  const cnt = new Map(); a.forEach(x => cnt.set(x, (cnt.get(x) || 0) + 1));
  const heap = [];
  for (const [v, c] of cnt) { heap.push([v, c]); heap.sort((p, q) => p[1] - q[1]); let drop = null; if (heap.length > k) drop = heap.shift(); A.step(`Push ${v} (count ${c}).${drop ? ` Too many: drop ${drop[0]} (count ${drop[1]}).` : ''}`, A.arr('min-heap (value:count)', heap.map(([x, y]) => `${x}:${y}`), { hl: { 0: 'alt' } })); }
  A.step(`The heap holds the top ${k}.`, A.text('Result', JSON.stringify(heap.map(h => h[0])), 'ok'));
}
A.scenario('k = 2', 'nums = [1,1,1,2,2,3]', () => run([1, 1, 1, 2, 2, 3], 2));
""",
        ),
        dict(
            name='Counting + bucket sort',
            idea='Count with a hash map, then drop each value into a bucket indexed by its count and read buckets from the top.',
            approach=r"""
**Bucket sort by frequency.** Count each value in a `MyHashMap`. A count is at most `n`, so put each value into `bucket[count]`.
Walk the buckets from `n` down to 1, collecting values until `k` are found.

* Time: **O(n)** — counting and bucketing are linear.
* Space: **O(n)** — the map and the buckets.
""",
            code=r"""
class TopKFrequent {
public:
    std::vector<int> topKFrequent(const std::vector<int>& nums, int k) {
        MyHashMap<int, int> count;
        for (int x : nums) ++count[x];
        std::vector<std::vector<int>> bucket(nums.size() + 1);
        for (const auto& e : count) bucket[e.value].push_back(e.key);
        std::vector<int> out(k);
        int filled = 0;
        for (int f = std::ssize(nums); f > 0 && filled < k; --f) {
            for (int v : bucket[f]) {
                if (filled < k) out[filled++] = v;
            }
        }
        return out;
    }
};
""",
            trace=r"""
function run(a, k) {
  const cnt = new Map();
  a.forEach(x => cnt.set(x, (cnt.get(x) || 0) + 1));
  A.step('Count every value in a hash map.', A.arr('nums', a), A.hashTable('count', cnt));
  const bucket = [...Array(a.length + 1)].map(() => []);
  for (const [v, c] of cnt) bucket[c].push(v);
  A.step('Put each value into the bucket matching its count. Counts never exceed n, so there are n + 1 buckets.', A.arr('bucket[count]', bucket.map(b => (b.length ? b.join(',') : ''))));
  const out = [];
  for (let f = a.length; f > 0 && out.length < k; f--) if (bucket[f].length) { for (const v of bucket[f]) if (out.length < k) out.push(v); A.step(`Bucket ${f} holds ${bucket[f].join(', ')}. Take ${out.length < k ? 'them' : 'what we need'}.`, A.arr('bucket[count]', bucket.map(b => (b.length ? b.join(',') : '')), { hl: { [f]: 'ok' } }), A.arr('top k', out)); }
  A.step(`The ${k} most frequent: [${out}].`, A.text('Result', JSON.stringify(out), 'ok'));
}
A.scenario('k = 2', 'nums = [1,1,1,2,2,3]', () => run([1, 1, 1, 2, 2, 3], 2));
""",
        ),
    ],
)
