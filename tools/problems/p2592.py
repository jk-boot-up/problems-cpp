"""2592. Maximize Greatness of an Array"""

PROBLEM = dict(
    num=2592,
    slug='maximize-greatness-of-an-array',
    title='Maximize Greatness of an Array',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
Rearrange `nums` into `perm`. The greatness is the number of indices with `perm[i] > nums[i]`. Return the largest possible greatness.

**Example**
```
[1,3,5,2,1,3,1] → 4
[1,2,3,4]       → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`
""",
    test=r"""
static MaximizeGreatness solution;

TEST(examples) {
    expectEqual(4, solution.maximizeGreatness({1, 3, 5, 2, 1, 3, 1}));
    expectEqual(3, solution.maximizeGreatness({1, 2, 3, 4}));
    expectEqual(0, solution.maximizeGreatness({5, 5, 5}));
}
""",
    versions=[
        dict(
            name='The largest frequency',
            idea='Only equal values stand in the way: the answer is n minus the largest count.',
            approach=r"""
**Counting argument.** In sorted order, pair each number with the one `m` places later, where `m` is the largest number of equal values. That one is always larger, which gives `n - m` pairs. More is impossible: the `m` equal numbers need `m` chains, each of which ends in one unbeaten number.

* Time: **O(n)** — one pass with a hash map.
* Space: **O(n)** — the counts.
""",
            code=r"""
class MaximizeGreatness {
public:
    int maximizeGreatness(const std::vector<int>& nums) {
        MyHashMap<int, int> count;
        int most = 0;
        for (int x : nums) most = std::max(most, ++count[x]);
        return std::ssize(nums) - most;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const c = new Map(); let m = 0; A.step('Count equal values.', A.arr('nums', a)); a.forEach((x, i) => { c.set(x, (c.get(x) || 0) + 1); m = Math.max(m, c.get(x)); A.step(`${x} seen ${c.get(x)} time${c.get(x) > 1 ? 's' : ''}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.hashTable('count', c, { hl: x }), A.vars({ most: m })); }); const s = a.slice().sort((x, y) => x - y); A.step(`Sorted, each number is beaten by the one ${m} places later.`, A.arr('nums', s), A.arr('partner', s.map((_, i) => s[i + m] ?? '–'))); A.step(`${a.length} − ${m} = ${a.length - m}.`, A.text('Result', a.length - m, 'ok'));
}
A.scenario('Repeated values', '[1,3,5,2,1,3,1]', () => run([1, 3, 5, 2, 1, 3, 1]));
""",
        ),
        dict(
            name='Beat the smallest open value',
            idea='In sorted order, every number beats the smallest one that has not been beaten yet.',
            approach=r"""
**Greedy matching.** Sort. `beaten` points to the smallest value without a larger partner. Go through all values: if one is larger than `nums[beaten]`, match them and move the pointer. Using a larger number than necessary would never help.

* Time: **O(n log n)** — sorting; the matching is one pass.
* Space: **O(1)** — besides sorting.
""",
            code=r"""
class MaximizeGreatness {
public:
    int maximizeGreatness(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int beaten = 0;
        for (int x : nums)
            if (x > nums[beaten]) ++beaten;
        return beaten;
    }
};
""",
            trace=r"""
function run(a) {
  a = a.slice().sort((x, y) => x - y); let b = 0; A.step('Sort the numbers.', A.arr('nums', a)); a.forEach((x, i) => { const w = x > a[b]; A.step(w ? `${x} beats ${a[b]} at ${b}: move the pointer.` : `${x} does not beat ${a[b]}.`, A.arr('nums', a, { hl: { ...Object.fromEntries([...Array(b).keys()].map(k => [k, 'sel'])), [b]: w ? 'ok' : 'alt', [i]: 'cur' } }), A.vars({ beaten: b + (w ? 1 : 0) })); if (w) b++; }); A.step(`Greatness ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Repeated values', '[1,3,5,2,1,3,1]', () => run([1, 3, 5, 2, 1, 3, 1]));
A.scenario('Different values', '[1,2,3,4]', () => run([1, 2, 3, 4]));
""",
        ),
    ],
)
