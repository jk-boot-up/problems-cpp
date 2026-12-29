"""1027. Longest Arithmetic Subsequence"""

PROBLEM = dict(
    num=1027,
    slug='longest-arithmetic-subsequence',
    title='Longest Arithmetic Subsequence',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
Return the length of the longest arithmetic subsequence of `nums`: the differences of neighbours are all the same; elements may be skipped.

**Example**
```
[3,6,9,12]          → 4
[9,4,7,2,10]        → 3   (4, 7, 10)
[20,1,15,3,10,5,8]  → 4   (20, 15, 10, 5)
```

**Constraints**
* `2 <= nums.length <= 1000`, `0 <= nums[i] <= 500`
""",
    test=r"""
static LongestArithmeticSubsequence solution;

TEST(examples) {
    expectEqual(4, solution.longestArithSeqLength({3, 6, 9, 12}));
    expectEqual(3, solution.longestArithSeqLength({9, 4, 7, 2, 10}));
    expectEqual(4, solution.longestArithSeqLength({20, 1, 15, 3, 10, 5, 8}));
    expectEqual(3, solution.longestArithSeqLength({5, 5, 5}));
}
""",
    versions=[
        dict(
            name='Fix the first two elements',
            idea='Every pair fixes a difference; scan the rest for the elements that continue it.',
            approach=r"""
**Follow each pair.** For `i < j`, the next expected value is known. Walk to the right and take the first match each time.

* Time: **O(n³)** — a scan for every pair.
* Space: **O(1)**
""",
            code=r"""
class LongestArithmeticSubsequence {
public:
    int longestArithSeqLength(const std::vector<int>& nums) {
        int best = 2;
        for (int i = 0; i < std::ssize(nums); ++i) {
            for (int j = i + 1; j < std::ssize(nums); ++j) {
                int d = nums[j] - nums[i], expected = nums[j] + d, length = 2;
                for (int k = j + 1; k < std::ssize(nums); ++k) {
                    if (nums[k] != expected) continue;
                    expected += d;
                    ++length;
                }
                best = std::max(best, length);
            }
        }
        return best;
    }
};
""",
            tc='n3',
            sc='1',
            trace=r"""
function run(a) {
  let b = 2; A.step('Every pair fixes the difference.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) { const d = a[j] - a[i]; let e = a[j] + d, n = 2; const hl = { [i]: 'cur', [j]: 'cur' }; for (let k = j + 1; k < a.length; k++) if (a[k] === e) { hl[k] = 'ok'; e += d; n++; } b = Math.max(b, n); A.step(`${a[i]}, ${a[j]}: difference ${d}, length ${n}.`, A.arr('nums', a, { hl }), A.vars({ best: b })); } A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Rising by three', '[9,4,7,2,10]', () => run([9, 4, 7, 2, 10]));
""",
        ),
        dict(
            name='DP by last index and difference',
            idea='For each element, remember for every difference how long a sequence ending there can be.',
            approach=r"""
**Extend by one element.** `length[i][d]` is the longest sequence ending at `i` with difference `d`. Every earlier `j` gives `d = nums[i] - nums[j]` and extends `length[j][d]`, or starts a pair of length 2. Differences lie between -500 and 500, so an array works.

* Time: **O(n²)** — all pairs.
* Space: **O(n · D)** — `D` is the number of possible differences, 1001.
""",
            code=r"""
class LongestArithmeticSubsequence {
public:
    int longestArithSeqLength(const std::vector<int>& nums) {
        std::vector<std::vector<int>> length(nums.size(), std::vector<int>(1001));  // sequence length minus 1
        int best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            for (int j = 0; j < i; ++j) {
                int d = nums[i] - nums[j] + 500;
                length[i][d] = std::max(length[i][d], length[j][d] + 1);
                best = std::max(best, length[i][d]);
            }
        }
        return best + 1;
    }
};
""",
            trace=r"""
function run(a) {
  const L = a.map(() => ({})); let b = 1; A.step('For each element, note the length for every difference.', A.arr('nums', a)); a.forEach((x, i) => { if (!i) return; for (let j = 0; j < i; j++) { const d = x - a[j]; L[i][d] = Math.max(L[i][d] || 0, (L[j][d] || 1) + 1); b = Math.max(b, L[i][d]); } const m = Math.max(...Object.values(L[i])), d = Object.keys(L[i]).find(k => L[i][k] === m), hl = { [i]: 'cur' }; if (m > 2) { let v = x - d; for (let j = i - 1; j >= 0; j--) if (a[j] === v) { hl[j] = 'ok'; v -= d; } } A.step(`Ending at ${x}: ${m > 2 ? `difference ${d} gives length ${m}` : 'only pairs so far'}.`, A.arr('nums', a, { hl }), A.map(`lengths at ${x} by difference`, L[i]), A.vars({ best: b })); }); A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Falling by five', '[20,1,15,3,10,5,8]', () => run([20, 1, 15, 3, 10, 5, 8]));
A.scenario('Rising by three', '[9,4,7,2,10]', () => run([9, 4, 7, 2, 10]));
""",
        ),
    ],
)
