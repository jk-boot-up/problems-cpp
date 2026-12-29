"""442. Find All Duplicates in an Array"""

PROBLEM = dict(
    num=442,
    slug='find-all-duplicates-in-an-array',
    title='Find All Duplicates in an Array',
    diff='Medium',
    topic='Arrays & Hashing',
    spec=r"""
`nums` has `n` values in `[1, n]`, each appearing once or twice. Return all values that appear twice, in O(n) time and O(1) extra space.

**Example**
```
[4,3,2,7,8,2,3,1] → [2,3],   [1,1,2] → [1],   [1] → []
```

**Constraints**
* `1 <= n <= 10^5`
""",
    test=r"""
static FindAllDuplicates solution;

TEST(examples) {
    expectEqual({2, 3}, solution.findDuplicates({4, 3, 2, 7, 8, 2, 3, 1}));
    expectEqual({1}, solution.findDuplicates({1, 1, 2}));
    expectEqual({}, solution.findDuplicates({1}));
}
""",
    versions=[
        dict(
            name='Hash set',
            idea='A number that is already in the set is a duplicate.',
            approach=r"""
**Remember all numbers.** No number occurs more than twice, so each duplicate is found exactly once.

* Time: **O(n)** — one set access per number.
* Space: **O(n)** — the set.
""",
            code=r"""
class FindAllDuplicates {
public:
    std::vector<int> findDuplicates(const std::vector<int>& nums) {
        MyHashSet<int> seen;
        std::vector<int> out;
        for (int x : nums)
            if (!seen.insert(x)) out.push_back(x);
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const S = new Set(), O = []; A.step('Put each number into a set.', A.arr('nums', a)); a.forEach((x, i) => { const d = S.has(x); S.add(x); if (d) O.push(x); A.step(d ? `${x} is already there: a duplicate.` : `${x} is new.`, A.arr('nums', a, { hl: { [i]: d ? 'ok' : 'cur' } }), A.hashTable('seen', S, { hl: x }), A.arr('duplicates', O, { noIdx: true })); }); A.step(`${O.length} duplicate${O.length === 1 ? '' : 's'}.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two duplicates', '[4,3,2,7,8,2,3,1]', () => run([4, 3, 2, 7, 8, 2, 3, 1]));
A.scenario('One duplicate', '[1,1,2]', () => run([1, 1, 2]));
""",
        ),
        dict(
            name='Sign marking in place',
            idea='Flip the sign at index v−1 when you see v; finding it already negative means v is a duplicate.',
            approach=r"""
**Signs as flags.** For each `v = |nums[i]|`: if `nums[v-1]` is already negative, `v` has been seen: record it; otherwise negate it.

* Time: **O(n)** — one pass.
* Space: **O(1)** — apart from the copy and output.
""",
            code=r"""
class FindAllDuplicates {
public:
    std::vector<int> findDuplicates(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::vector<int> out;
        for (int x : a) {
            int i = std::abs(x) - 1;
            if (a[i] < 0) out.push_back(i + 1);
            else a[i] = -a[i];
        }
        return out;
    }
};
""",
            trace=r"""
function run(nums) {
  const a = nums.slice(), out = [];
  a.forEach((_, k) => { const v = Math.abs(a[k]), i = v - 1; if (a[i] < 0) { out.push(v); A.step(`${v}: slot ${i} is already negative, so ${v} is a duplicate.`, A.arr('nums', a, { hl: { [k]: 'cur', [i]: 'bad' } }), A.arr('duplicates', out)); } else { a[i] = -a[i]; A.step(`${v}: mark slot ${i}.`, A.arr('nums', a, { hl: { [k]: 'cur', [i]: 'alt' } }), A.arr('duplicates', out)); } });
  A.step(`Duplicates: [${out}].`, A.text('Result', JSON.stringify(out), 'ok'));
}
A.scenario('Classic', 'nums = [4,3,2,7,8,2,3,1]', () => run([4, 3, 2, 7, 8, 2, 3, 1]));
""",
        ),
    ],
)
