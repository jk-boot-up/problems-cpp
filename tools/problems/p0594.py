"""594. Longest Harmonious Subsequence"""

PROBLEM = dict(
    num=594,
    slug='longest-harmonious-subsequence',
    title='Longest Harmonious Subsequence',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
A **harmonious** array has a difference of exactly 1 between its maximum and minimum. Return the length of the longest harmonious
subsequence of `nums`.

**Example**
```
[1,3,2,2,5,2,3,7] → 5 ([3,2,2,2,3]),   [1,2,3,4] → 2,   [1,1,1,1] → 0
```

**Constraints**
* `1 <= nums.length <= 2 * 10^4`
""",
    test=r"""
static LongestHarmoniousSubsequence solution;

TEST(examples) {
    expectEqual(5, solution.findLHS({1, 3, 2, 2, 5, 2, 3, 7}));
    expectEqual(2, solution.findLHS({1, 2, 3, 4}));
    expectEqual(0, solution.findLHS({1, 1, 1, 1}));
}
""",
    versions=[
        dict(
            name='Try each number as the smaller one',
            idea='For each value x, count how often x and x + 1 occur.',
            approach=r"""
**Brute force.** The subsequence may skip elements, so only the counts matter. It must contain both values.

* Time: **O(n²)** — one pass per number.
* Space: **O(1)**
""",
            code=r"""
class LongestHarmoniousSubsequence {
public:
    int findLHS(const std::vector<int>& nums) {
        int best = 0;
        for (int x : nums) {
            int same = 0, larger = 0;
            for (int y : nums) {
                if (y == x) ++same;
                else if (y - 1 == x) ++larger;
            }
            if (larger > 0) best = std::max(best, same + larger);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let b = 0; A.step('Test each number as the smaller value.', A.arr('nums', a)); a.forEach((x, i) => { const S = a.map((_, j) => j).filter(j => a[j] === x), L = a.map((_, j) => j).filter(j => a[j] === x + 1), n = L.length ? S.length + L.length : 0; b = Math.max(b, n); A.step(n ? `${x} and ${x + 1} occur ${S.length} + ${L.length} = ${n} times.` : `${x + 1} does not occur.`, A.arr('nums', a, { hl: { ...Object.fromEntries(S.map(j => [j, 'sel'])), ...Object.fromEntries(L.map(j => [j, 'ok'])), [i]: 'cur' } }), A.vars({ best: b })); }); A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Five numbers', '[1,3,2,2,5,2,3,7]', () => run([1, 3, 2, 2, 5, 2, 3, 7]));
A.scenario('Neighbours only', '[1,2,3,4]', () => run([1, 2, 3, 4]));
""",
        ),
        dict(
            name='Sort and slide a window',
            idea='In sorted order, the wanted numbers stand side by side.',
            approach=r"""
**Two pointers.** Move the left end as long as the difference is larger than 1. If it is exactly 1, the window is a candidate.

* Time: **O(n log n)** — sorting; the window moves in O(n).
* Space: **O(1)** — sorted in place; the sort needs O(log n) of stack.
""",
            code=r"""
class LongestHarmoniousSubsequence {
public:
    int findLHS(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int best = 0;
        for (int left = 0, right = 0; right < std::ssize(nums); ++right) {
            while (nums[right] - nums[left] > 1) ++left;
            if (nums[right] - nums[left] == 1) best = std::max(best, right - left + 1);
        }
        return best;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(a) {
  a = a.slice().sort((x, y) => x - y); A.step('Sort the numbers.', A.arr('nums', a)); let b = 0, l = 0; a.forEach((x, r) => { while (x - a[l] > 1) l++; const d = x - a[l]; if (d) b = Math.max(b, r - l + 1); A.step(d ? `${a[l]} and ${x} differ by 1: length ${r - l + 1}.` : `Only the value ${x}: no candidate.`, A.arr('nums', a, { range: [l, r], hl: { [l]: 'sel', [r]: d ? 'ok' : 'cur' } }), A.vars({ best: b })); }); A.step(`${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Five numbers', '[1,3,2,2,5,2,3,7]', () => run([1, 3, 2, 2, 5, 2, 3, 7]));
A.scenario('Only equal numbers', '[1,1,1,1]', () => run([1, 1, 1, 1]));
""",
        ),
        dict(
            name='Count pairs of adjacent values',
            idea='A harmonious subsequence uses only two values x and x + 1; count values and try every x.',
            approach=r"""
**Counting.** Count each value in a `MyHashMap`. For each value `x` that also has `x + 1`, the subsequence of all `x` and `x + 1` has length
`count[x] + count[x+1]`.

* Time: **O(n)** — counting and one pass over the keys.
* Space: **O(n)** — the map.
""",
            code=r"""
class LongestHarmoniousSubsequence {
public:
    int findLHS(const std::vector<int>& nums) {
        MyHashMap<int, int> count;
        for (int x : nums) ++count[x];
        int best = 0;
        for (const auto& e : count) {
            std::optional<int> up = count.get(e.key + 1);
            if (up.has_value()) best = std::max(best, e.value + *up);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  const cnt = new Map(); a.forEach(x => cnt.set(x, (cnt.get(x) || 0) + 1)); let best = 0;
  A.step('Count every value.', A.arr('nums', a), A.hashTable('counts', cnt));
  for (const [x, c] of [...cnt].sort((p, q) => p[0] - q[0])) { if (cnt.has(x + 1)) { const len = c + cnt.get(x + 1); best = Math.max(best, len); A.step(`Values ${x} and ${x + 1}: ${c} + ${cnt.get(x + 1)} = ${len}. Best ${best}.`, A.arr('nums', a, { hl: Object.fromEntries(a.map((v, i) => [i, v === x || v === x + 1 ? 'ok' : 'dim'])) }), A.vars({ best })); } }
  A.step(`Longest harmonious subsequence: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Classic', 'nums = [1,3,2,2,5,2,3,7]', () => run([1, 3, 2, 2, 5, 2, 3, 7]));
""",
        ),
    ],
)
