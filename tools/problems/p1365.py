"""1365. How Many Numbers Are Smaller Than the Current Number"""

PROBLEM = dict(
    num=1365,
    slug='how-many-numbers-are-smaller-than-the-current-number',
    title='How Many Numbers Are Smaller Than the Current Number',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
For each `nums[i]`, return how many other values in `nums` are strictly smaller.

**Example**
```
[8,1,2,2,3] → [4,0,1,1,3],   [6,5,4,8] → [2,1,0,3],   [7,7,7,7] → [0,0,0,0]
```

**Constraints**
* `2 <= nums.length <= 500`; `0 <= nums[i] <= 100`
""",
    test=r"""
static SmallerThanCurrent solution;

TEST(examples) {
    expectEqual({4, 0, 1, 1, 3}, solution.smallerNumbersThanCurrent({8, 1, 2, 2, 3}));
    expectEqual({2, 1, 0, 3}, solution.smallerNumbersThanCurrent({6, 5, 4, 8}));
    expectEqual({0, 0, 0, 0}, solution.smallerNumbersThanCurrent({7, 7, 7, 7}));
}
""",
    versions=[
        dict(
            name='Compare all pairs',
            idea='Count the smaller numbers for each number separately.',
            approach=r"""
**Brute force.** Equal numbers do not count.

* Time: **O(n²)** — `n` comparisons per number.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class SmallerThanCurrent {
public:
    std::vector<int> smallerNumbersThanCurrent(const std::vector<int>& nums) {
        std::vector<int> out(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int x : nums)
                if (x < nums[i]) ++out[i];
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  const O = a.map(() => ''); A.step('Compare each number with all others.', A.arr('nums', a)); a.forEach((x, i) => { const S = a.map((_, j) => j).filter(j => a[j] < x); O[i] = S.length; A.step(`${x}: ${S.length} smaller number${S.length === 1 ? '' : 's'}.`, A.arr('nums', a, { hl: { ...Object.fromEntries(S.map(j => [j, 'ok'])), [i]: 'cur' } }), A.arr('result', O, { hl: { [i]: 'ok' } })); }); A.step('Done.', A.arr('Result', O));
}
A.scenario('Repeated number', '[8,1,2,2,3]', () => run([8, 1, 2, 2, 3]));
A.scenario('Different numbers', '[6,5,4,8]', () => run([6, 5, 4, 8]));
""",
        ),
        dict(
            name='Position in sorted order',
            idea='The first position of a number in the sorted array is its result.',
            approach=r"""
**Sorting.** Exactly the smaller numbers stand before the first occurrence. A map stores this position for each value.

* Time: **O(n log n)** — sorting a copy.
* Space: **O(n)** — copy and map.
""",
            code=r"""
class SmallerThanCurrent {
public:
    std::vector<int> smallerNumbersThanCurrent(const std::vector<int>& nums) {
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        MyHashMap<int, int> first;
        for (int i = 0; i < std::ssize(sorted); ++i) first.putIfAbsent(sorted[i], i);
        std::vector<int> out(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i) out[i] = first.at(nums[i]);
        return out;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a) {
  const S = a.slice().sort((x, y) => x - y), F = new Map(), O = a.map(() => ''); A.step('Sort a copy.', A.arr('nums', a), A.arr('sorted', S)); S.forEach((x, i) => { const n = !F.has(x); if (n) F.set(x, i); A.step(n ? `${x} is first at ${i}.` : `${x} is already stored.`, A.arr('sorted', S, { hl: { [i]: n ? 'ok' : 'cur' } }), A.hashTable('first', F, { hl: x })); }); a.forEach((x, i) => { O[i] = F.get(x); A.step(`${x}: ${O[i]} smaller number${O[i] === 1 ? '' : 's'}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.hashTable('first', F, { hl: x }), A.arr('result', O, { hl: { [i]: 'ok' } })); }); A.step('Done.', A.arr('Result', O));
}
A.scenario('Repeated number', '[8,1,2,2,3]', () => run([8, 1, 2, 2, 3]));
""",
        ),
        dict(
            name='Counting sort prefix sums',
            idea='Values are small (0–100): count them, then prefix-sum the counts.',
            approach=r"""
**Counting.** `count[v]` holds how many times `v` appears; turn it into "how many values are less than v" with a running sum.

* Time: **O(n + R)** — R = 101 possible values.
* Space: **O(R)** — the count array.
""",
            code=r"""
class SmallerThanCurrent {
public:
    std::vector<int> smallerNumbersThanCurrent(const std::vector<int>& nums) {
        std::vector<int> less(102);
        for (int x : nums) ++less[x + 1];
        for (int v = 1; v < std::ssize(less); ++v) less[v] += less[v - 1];
        std::vector<int> out(nums.size());
        for (int i = 0; i < std::ssize(nums); ++i) out[i] = less[nums[i]];
        return out;
    }
};
""",
            trace=r"""
function run(a) {
  const mx = Math.max(...a), cnt = new Array(mx + 1).fill(0); a.forEach(x => cnt[x]++);
  A.step('Count how many times each value appears.', A.arr('nums', a), A.arr('count (index = value)', cnt));
  const less = []; let run = 0; cnt.forEach((c, v) => { less.push(run); run += c; });
  A.step('Running total: less[v] = how many values are below v.', A.arr('less (index = value)', less));
  const out = a.map(x => less[x]);
  A.step(`Look up each number: [${out}].`, A.arr('nums', a), A.arr('answer', out, { hl: Object.fromEntries(out.map((_, i) => [i, 'ok'])) }));
}
A.scenario('Classic', 'nums = [8,1,2,2,3]', () => run([8, 1, 2, 2, 3]));
""",
        ),
    ],
)
