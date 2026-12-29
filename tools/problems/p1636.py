"""1636. Sort Array by Increasing Frequency"""

PROBLEM = dict(
    num=1636,
    slug='sort-array-by-increasing-frequency',
    title='Sort Array by Increasing Frequency',
    diff='Easy',
    topic='Sorting',
    spec=r"""
Sort `nums` by increasing frequency of the values. Values with the same frequency are in decreasing order.

**Example**
```
[1,1,2,2,2,3]          → [3,1,1,2,2,2]
[2,3,1,3,2]            → [1,3,3,2,2]
[-1,1,-6,4,5,-6,1,4,1] → [5,-1,4,4,-6,-6,1,1,1]
```

**Constraints**
* `1 <= nums.length <= 100`, `-100 <= nums[i] <= 100`
""",
    test=r"""
static FrequencySort solution;

TEST(examples) {
    expectEqual({3, 1, 1, 2, 2, 2}, solution.frequencySort({1, 1, 2, 2, 2, 3}));
    expectEqual({1, 3, 3, 2, 2}, solution.frequencySort({2, 3, 1, 3, 2}));
    expectEqual({5, -1, 4, 4, -6, -6, 1, 1, 1}, solution.frequencySort({-1, 1, -6, 4, 5, -6, 1, 4, 1}));
}
""",
    versions=[
        dict(
            name='Repeatedly pick the rarest',
            idea='Find the next value by scanning all counts.',
            approach=r"""
**Selection.** With only 201 possible values, use a count array. Again and again choose the value with the smallest count left (the larger one on ties), write it out and mark it as done.

* Time: **O(U²) + O(n)** — `U` is the number of possible values, 201 here.
* Space: **O(U)** — the counts.
""",
            code=r"""
class FrequencySort {
public:
    std::vector<int> frequencySort(const std::vector<int>& nums) {
        std::vector<int> count(201);
        std::vector<int> out(nums.size());
        for (int x : nums) ++count[x + 100];
        for (int k = 0; k < std::ssize(out);) {
            int best = -1;
            for (int v = 0; v < 201; ++v)
                if (count[v] > 0 && (best < 0 || count[v] <= count[best])) best = v;
            for (; count[best] > 0; --count[best]) out[k++] = best - 100;
        }
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  const c = {}, o = []; a.forEach(x => (c[x] = (c[x] || 0) + 1)); A.step('Count each value.', A.arr('nums', a), A.map('count', c)); while (Object.keys(c).length) { const b = Object.keys(c).map(Number).sort((x, y) => c[x] - c[y] || y - x)[0]; for (let i = 0; i < c[b]; i++) o.push(b); A.step(`Smallest count left: ${c[b]}, value ${b}. Write it out.`, A.map('count', c, { hl: String(b) }), A.arr('result', o)); delete c[b]; } A.step('No value is left.', A.arr('Result', o));
}
A.scenario('Tie between two values', '[2,3,1,3,2]', () => run([2, 3, 1, 3, 2]));
""",
        ),
        dict(
            name='Sort by count, then value',
            idea='Count every value and sort with a comparator: rare values first, larger values first among equals.',
            approach=r"""
**Two keys.** Count with a hash map. Compare two numbers first by count, then by value in reverse.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — counts and the sorted copy.
""",
            code=r"""
class FrequencySort {
public:
    std::vector<int> frequencySort(const std::vector<int>& nums) {
        MyHashMap<int, int> count;
        for (int x : nums) ++count[x];
        std::vector<int> out = nums;
        std::sort(out.begin(), out.end(), [&](int a, int b) {
            int ca = count.at(a), cb = count.at(b);
            return ca != cb ? ca < cb : a > b;
        });
        return out;
    }
};
""",
            trace=r"""
function run(a) {
  const c = {}; A.step('Count each value.', A.arr('nums', a)); a.forEach(x => (c[x] = (c[x] || 0) + 1)); A.step('These are the counts.', A.arr('nums', a), A.map('count', c)); const s = a.slice().sort((x, y) => c[x] - c[y] || y - x), v = [...new Set(s)]; const o = []; v.forEach((x, i) => { o.push(...a.filter(y => y === x)); const p = v[i - 1]; A.step(p === undefined ? `${x} is rarest: count ${c[x]}.` : c[p] === c[x] ? `${x} has the same count as ${p} but is smaller: next.` : `${x} occurs ${c[x]} times: next.`, A.map('count', c, { hl: String(x) }), A.arr('result', o, { hl: Object.fromEntries(o.map((y, k) => [k, y === x ? 'ok' : ''])) })); }); A.step('Sorted by frequency.', A.arr('Result', o));
}
A.scenario('Tie between two values', '[2,3,1,3,2]', () => run([2, 3, 1, 3, 2]));
A.scenario('Negative numbers', '9 numbers', () => run([-1, 1, -6, 4, 5, -6, 1, 4, 1]));
""",
        ),
    ],
)
