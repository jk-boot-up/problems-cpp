"""448. Find All Numbers Disappeared in an Array"""

PROBLEM = dict(
    num=448,
    slug='find-all-numbers-disappeared-in-an-array',
    title='Find All Numbers Disappeared in an Array',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
`nums` has `n` values in `[1, n]`. Return every number in `[1, n]` that does not appear.

**Example**
```
[4,3,2,7,8,2,3,1] → [5,6],   [1,1] → [2]
```

**Constraints**
* `1 <= n <= 10^5`

**Follow-up:** no extra space (the output does not count).
""",
    test=r"""
static FindDisappearedNumbers solution;

TEST(examples) {
    expectEqual({5, 6}, solution.findDisappearedNumbers({4, 3, 2, 7, 8, 2, 3, 1}));
    expectEqual({2}, solution.findDisappearedNumbers({1, 1}));
}
""",
    versions=[
        dict(
            name='Mark the numbers in a table',
            idea='Write down which numbers occur and collect the others.',
            approach=r"""
**Presence table.** The numbers lie between 1 and `n`, so a `bool` array is enough.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the table.
""",
            code=r"""
class FindDisappearedNumbers {
public:
    std::vector<int> findDisappearedNumbers(const std::vector<int>& nums) {
        std::vector<bool> seen(nums.size() + 1);
        for (int x : nums) seen[x] = true;
        std::vector<int> out;
        for (int x = 1; x <= std::ssize(nums); ++x)
            if (!seen[x]) out.push_back(x);
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const n = a.length, S = Array(n + 1).fill(''); S[0] = '–'; A.step(`The numbers lie between 1 and ${n}.`, A.arr('nums', a), A.arr('seen', S)); a.forEach((x, i) => { const w = S[x]; S[x] = '✓'; A.step(w ? `${x} is already marked.` : `Mark ${x}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('seen', S, { hl: { [x]: 'ok' } })); }); const M = S.map((_, i) => i).filter(i => !S[i]); A.step(`${M.length} place${M.length === 1 ? ' is' : 's are'} empty.`, A.arr('seen', S, { hl: Object.fromEntries(M.map(i => [i, 'bad'])) })); A.step('Done.', A.arr('Result', M, { noIdx: true }));
}
A.scenario('Two missing', '[4,3,2,7,8,2,3,1]', () => run([4, 3, 2, 7, 8, 2, 3, 1]));
A.scenario('One missing', '[1,1]', () => run([1, 1]));
""",
        ),
        dict(
            name='Sign marking in place',
            idea='Mark value v as seen by making nums[v−1] negative; indices left positive are the missing numbers.',
            approach=r"""
**Signs as flags.** For each value `v = |nums[i]|`, make `nums[v-1]` negative. Afterwards, index `i` still positive means `i + 1` never
appeared. (We work on a copy so the input is untouched.)

* Time: **O(n)** — two passes.
* Space: **O(1)** — apart from the copy and output.
""",
            code=r"""
class FindDisappearedNumbers {
public:
    std::vector<int> findDisappearedNumbers(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        for (int x : a) {
            int i = std::abs(x) - 1;
            if (a[i] > 0) a[i] = -a[i];
        }
        std::vector<int> out;
        for (int i = 0; i < std::ssize(a); ++i) {
            if (a[i] > 0) out.push_back(i + 1);
        }
        return out;
    }
};
""",
            trace=r"""
function run(nums) {
  const a = nums.slice();
  A.step('Use the sign of each slot as a "seen" flag: value v marks slot v − 1 by making it negative.', A.arr('nums', a));
  a.forEach((_, k) => { const v = Math.abs(a[k]), i = v - 1; const was = a[i] < 0; if (!was) a[i] = -a[i]; A.step(`Value ${v}: ${was ? `slot ${i} is already marked` : `mark slot ${i}`}.`, A.arr('nums', a, { hl: { [k]: 'cur', [i]: 'alt' } })); });
  const out = a.map((v, i) => (v > 0 ? i + 1 : null)).filter(Boolean);
  A.step(`Slots still positive belong to missing numbers: [${out}].`, A.arr('nums', a, { hl: Object.fromEntries(a.map((v, i) => [i, v > 0 ? 'ok' : 'dim'])) }), A.text('Result', JSON.stringify(out), 'ok'));
}
A.scenario('Two missing', 'nums = [4,3,2,7,8,2,3,1]', () => run([4, 3, 2, 7, 8, 2, 3, 1]));
""",
        ),
    ],
)
