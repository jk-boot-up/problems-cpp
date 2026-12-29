"""632. Smallest Range Covering Elements from K Lists"""

PROBLEM = dict(
    num=632,
    slug='smallest-range-covering-elements-from-k-lists',
    title='Smallest Range Covering Elements from K Lists',
    diff='Hard',
    topic='Heap',
    spec=r"""
Given `k` sorted lists, return the smallest range `[a, b]` containing at least one number of each. A range is smaller if it is shorter, or equally long with a smaller start.

**Example**
```
[[4,10,15,24,26],[0,9,12,20],[5,18,22,30]] → [20,24]
[[1,2,3],[1,2,3],[1,2,3]]                  → [1,1]
```

**Constraints**
* `1 <= k <= 3500`, lists of up to 50 numbers
""",
    test=r"""
static SmallestRangeKLists solution;

TEST(examples) {
    expectEqual({20, 24}, solution.smallestRange({{4, 10, 15, 24, 26}, {0, 9, 12, 20}, {5, 18, 22, 30}}));
    expectEqual({1, 1}, solution.smallestRange({{1, 2, 3}, {1, 2, 3}, {1, 2, 3}}));
    expectEqual({7, 7}, solution.smallestRange({{7}}));
    expectEqual({3, 10}, solution.smallestRange({{1, 3}, {10, 20}}));
}
""",
    versions=[
        dict(
            name='Merge and slide a window',
            idea='Sort all numbers with their list number and find the shortest window that has every list.',
            approach=r"""
**Minimum window.** After sorting, the answer is the shortest stretch that contains all `k` list numbers. Extend it to the right; while it is complete, record it and shrink from the left.

* Time: **O(N log N)** — sorting everything.
* Space: **O(N)** — the merged list.
""",
            code=r"""
class SmallestRangeKLists {
public:
    std::vector<int> smallestRange(const std::vector<std::vector<int>>& nums) {
        std::vector<std::pair<int, int>> all;  // value, index of its list
        for (int i = 0; i < std::ssize(nums); ++i) {
            for (int x : nums[i]) all.emplace_back(x, i);
        }
        std::sort(all.begin(), all.end());
        std::vector<int> count(nums.size()), best;
        int left = 0, missing = std::ssize(nums);
        for (const auto& [value, list] : all) {
            if (count[list]++ == 0) --missing;
            while (missing == 0) {
                const auto& [first, firstList] = all[left++];
                if (best.empty() || value - first < best[1] - best[0]) best = {first, value};
                if (--count[firstList] == 0) ++missing;
            }
        }
        return best;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(L) {
  const a = L.flatMap((l, i) => l.map(x => [x, i])).sort((x, y) => x[0] - y[0]), c = L.map(() => 0); let l = 0, best = null; const V = (r, x) => [A.arr('numbers', a.map(e => e[0]), { ...(l <= r ? { range: [l, r] } : {}), hl: x }), A.arr('from list', a.map(e => e[1]), { noIdx: true })]; A.step('Merge all numbers and remember their list.', V(-1, {}));
  a.forEach((e, r) => { c[e[1]]++; if (c.every(Boolean)) { const s = l; while (c.every(Boolean)) { if (!best || e[0] - a[l][0] < best[1] - best[0]) best = [a[l][0], e[0]]; c[a[l][1]]--; l++; } A.step(`${e[0]} completes the window. Shrinking from the left gives [${a[l - 1][0]}, ${e[0]}].`, V(r, { [r]: 'cur', [l - 1]: 'ok' }), A.vars({ best: `[${best}]` })); } else A.step(`Add ${e[0]}. List${c.filter(x => !x).length > 1 ? 's' : ''} ${c.flatMap((x, i) => (x ? [] : [i])).join(', ')} still missing.`, V(r, { [r]: 'cur' })); });
  A.step(`Smallest range: [${best}].`, A.text('Result', `[${best}]`, 'ok'));
}
A.scenario('Three lists', '5, 4 and 4 numbers', () => run([[4, 10, 15, 24, 26], [0, 9, 12, 20], [5, 18, 22, 30]]));
""",
        ),
        dict(
            name='Heap with one element per list',
            idea='Hold one element of every list; the only way to shrink the range is to advance the smallest.',
            approach=r"""
**Move the minimum.** A min-heap holds the current element of each list, and a variable the largest of them. Together they give a valid range. Raising the maximum never helps, so replace the minimum by the next element of its list. When a list ends, no further
range can include it.

* Time: **O(N log k)** — `N` numbers in total.
* Space: **O(k)** — the heap.
""",
            code=r"""
class SmallestRangeKLists {
public:
    std::vector<int> smallestRange(const std::vector<std::vector<int>>& nums) {
        // value, list, index
        auto heapOrder = [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] > b[0]; };
        std::priority_queue<std::vector<int>, std::vector<std::vector<int>>, decltype(heapOrder)> heap(heapOrder);
        int max = INT_MIN;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int x = nums[i].front();
            heap.push({x, i, 0});
            max = std::max(max, x);
        }
        std::vector<int> best = {heap.top()[0], max};
        while (true) {
            std::vector<int> min = heap.top();
            heap.pop();
            if (max - min[0] < best[1] - best[0]) best = {min[0], max};
            const std::vector<int>& list = nums[min[1]];
            if (min[2] + 1 == std::ssize(list)) return best;
            int x = list[min[2] + 1];
            max = std::max(max, x);
            heap.push({x, min[1], min[2] + 1});
        }
    }
};
""",
            trace=r"""
function run(L) {
  const p = L.map(() => 0); let best = null; A.step('Point at the first element of every list.', L.map((l, i) => A.arr(`list ${i}`, l, { hl: { 0: 'cur' } })));
  for (; ;) { const v = L.map((l, i) => l[p[i]]), mn = Math.min(...v), mx = Math.max(...v), i = v.indexOf(mn), w = !best || mx - mn < best[1] - best[0]; if (w) best = [mn, mx]; const end = p[i] + 1 === L[i].length; A.step(`Range [${mn}, ${mx}], length ${mx - mn}${w ? ': new best' : ''}. ${end ? `List ${i} has no more numbers: stop.` : `Advance the minimum in list ${i}.`}`, L.map((l, k) => A.arr(`list ${k}`, l, { hl: { [p[k]]: v[k] === mn ? 'ok' : v[k] === mx ? 'alt' : 'cur' } })), A.vars({ best: `[${best}]` })); if (end) break; p[i]++; }
  A.step(`Smallest range: [${best}].`, A.text('Result', `[${best}]`, 'ok'));
}
A.scenario('Three lists', '5, 4 and 4 numbers', () => run([[4, 10, 15, 24, 26], [0, 9, 12, 20], [5, 18, 22, 30]]));
A.scenario('Equal lists', '[1,2,3] three times', () => run([[1, 2, 3], [1, 2, 3], [1, 2, 3]]));
""",
        ),
    ],
)
