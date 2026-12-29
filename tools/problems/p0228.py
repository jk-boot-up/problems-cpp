"""228. Summary Ranges"""

PROBLEM = dict(
    num=228,
    slug='summary-ranges',
    title='Summary Ranges',
    diff='Easy',
    topic='Intervals',
    spec=r"""
`nums` is sorted and has no duplicates. Return the smallest sorted list of ranges that covers every number exactly. A range
`[a,b]` is written `"a->b"` if `a != b`, else `"a"`.

**Example 1**
```
Input:  nums = [0,1,2,4,5,7]
Output: ["0->2","4->5","7"]
```

**Example 2**
```
Input:  nums = [0,2,3,4,6,8,9]
Output: ["0","2->4","6","8->9"]
```

**Constraints**
* `0 <= nums.length <= 20`; values fit in 32-bit integers; sorted, unique.
""",
    test=r"""
static SummaryRanges solution;

TEST(example1) { expectEqual({"0->2", "4->5", "7"}, solution.summaryRanges({0, 1, 2, 4, 5, 7})); }

TEST(example2) { expectEqual({"0", "2->4", "6", "8->9"}, solution.summaryRanges({0, 2, 3, 4, 6, 8, 9})); }

TEST(empty) { expectEqual({}, solution.summaryRanges({})); }
""",
    versions=[
        dict(
            name='Single scan',
            idea='Walk the sorted unique values, extending a range while the next value is exactly one more.',
            approach=r"""
**Grow each range.** Mark a range start `i`; advance `j` while `nums[j+1] == nums[j] + 1`. Emit the range and continue from `j + 1`.

* Time: **O(n)** — each value is visited once.
* Space: **O(1)** — apart from the output.
""",
            code=r"""
class SummaryRanges {
public:
    std::vector<std::string> summaryRanges(const std::vector<int>& nums) {
        std::vector<std::string> out;
        for (int i = 0; i < std::ssize(nums);) {
            int j = i;
            while (j + 1 < std::ssize(nums) && nums[j + 1] == nums[j] + 1) ++j;
            out.push_back(i == j ? std::to_string(nums[i]) : std::to_string(nums[i]) + "->" + std::to_string(nums[j]));
            i = j + 1;
        }
        return out;
    }
};
""",
            trace=r"""
function run(a) {
  const out = [];
  A.step('Grow a range while the next number is exactly one more.', A.arr('nums', a), A.arr('ranges', out));
  for (let i = 0; i < a.length;) {
    let j = i;
    while (j + 1 < a.length && a[j + 1] === a[j] + 1) j++;
    out.push(i === j ? String(a[i]) : `${a[i]}->${a[j]}`);
    A.step(i === j ? `${a[i]} stands alone.` : `${a[i]} to ${a[j]} are consecutive.${j + 1 < a.length ? ` ${a[j + 1]} breaks the run.` : ''}`, A.arr('nums', a, { range: [i, j], hl: { [i]: 'ok', [j]: 'ok' } }), A.arr('ranges', out, { hl: { [out.length - 1]: 'ok' } }));
    i = j + 1;
  }
  A.step(`Ranges: ${JSON.stringify(out)}.`, A.text('Result', JSON.stringify(out), 'ok'));
}
A.scenario('Classic', 'nums = [0,1,2,4,5,7]', () => run([0, 1, 2, 4, 5, 7]));
A.scenario('Singles and runs', 'nums = [0,2,3,4,6,8,9]', () => run([0, 2, 3, 4, 6, 8, 9]));
""",
        ),
        dict(
            name='Jump to the end of each run',
            idea='In a run, number and index grow together, which a binary search can use.',
            approach=r"""
**Exponential and binary search.** In a run from `start`, `nums[i] - nums[start]` equals `i - start`. This is true up to the end of the run and false afterwards, so the end can be searched in doubling steps. Long runs are skipped quickly; for many short runs, it is not better than one pass.

* Time: **O(r · log n)** — `r` runs; at most O(n), since a run of length `l` needs O(log l) steps.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class SummaryRanges {
public:
    std::vector<std::string> summaryRanges(const std::vector<int>& nums) {
        std::vector<std::string> out;
        int start = 0;
        while (start < std::ssize(nums)) {
            int step = 1;
            while (inRun(nums, start, start + step)) step *= 2;
            int end = start + step / 2;
            for (; step > 0; step /= 2)
                if (inRun(nums, start, end + step)) end += step;
            out.push_back(start == end ? std::to_string(nums[start])
                                       : std::to_string(nums[start]) + "->" + std::to_string(nums[end]));
            start = end + 1;
        }
        return out;
    }

private:
    bool inRun(const std::vector<int>& nums, int start, int i) {
        return i < std::ssize(nums) && static_cast<long long>(nums[i]) - nums[start] == i - start;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a) {
  const O = []; let s = 0; A.step('Inside a run, number minus index stays the same.', A.arr('nums', a), A.arr('number - index', a.map((x, i) => x - i))); const I = i => i < a.length && a[i] - a[s] === i - s; while (s < a.length) { let k = 1; const H = {}; while (I(s + k)) { H[s + k] = 'sel'; k *= 2; } if (s + k < a.length) H[s + k] = 'bad'; let e = s + (k >> 1); A.step(`From ${a[s]}: double the step up to ${k}.`, A.arr('nums', a, { hl: { ...H, [s]: 'cur' } }), A.vars({ start: s, step: k })); for (; k > 0; k >>= 1) if (I(e + k)) e += k; O.push(s === e ? `${a[s]}` : `${a[s]}->${a[e]}`); A.step(`The run ends at ${a[e]}: ${O.at(-1)}.`, A.arr('nums', a, { range: [s, e], hl: { [e]: 'ok' } }), A.arr('ranges', O, { noIdx: true })); s = e + 1; } A.step(`${O.length} ranges.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('One long run', '[0,1,2,3,4,5,6,9]', () => run([0, 1, 2, 3, 4, 5, 6, 9]));
A.scenario('Short runs', '[0,2,3,4,6,8,9]', () => run([0, 2, 3, 4, 6, 8, 9]));
""",
        ),
    ],
)
