"""3202. Find the Maximum Length of Valid Subsequence II"""

PROBLEM = dict(
    num=3202,
    slug='find-the-maximum-length-of-valid-subsequence-ii',
    title='Find the Maximum Length of Valid Subsequence II',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
A subsequence is valid if the sums of all pairs of neighbours have the same remainder when divided by `k`. Return the length of the longest one.

**Example**
```
[1,2,3,4,5], k = 2   → 5
[1,4,2,3,1,4], k = 3 → 4   ([1,4,1,4])
```

**Constraints**
* `2 <= nums.length <= 1000`, `1 <= k <= 1000`
""",
    test=r"""
static ValidSubsequenceTwo solution;

TEST(examples) {
    expectEqual(5, solution.maximumLength({1, 2, 3, 4, 5}, 2));
    expectEqual(4, solution.maximumLength({1, 4, 2, 3, 1, 4}, 3));
    expectEqual(3, solution.maximumLength({7, 9, 2}, 1));
    expectEqual(2, solution.maximumLength({1, 2}, 10));
}
""",
    versions=[
        dict(
            name='Table of the last two remainders',
            idea='In a valid subsequence the remainders alternate, so the last two describe it completely.',
            approach=r"""
**State = last two.** If all neighbouring sums agree, the remainders are `a, b, a, b, …`. `length[a][b]` is the longest one that ends with `a, b`. A new number with remainder `x` extends every sequence that ends with `x, a` to one that ends with `a, x`.

* Time: **O(n · k)** — all `k` partners for each number.
* Space: **O(k²)** — the table.
""",
            code=r"""
class ValidSubsequenceTwo {
public:
    int maximumLength(const std::vector<int>& nums, int k) {
        std::vector<std::vector<int>> length(k, std::vector<int>(k));
        int longest = 0;
        for (int num : nums) {
            int x = num % k;
            for (int a = 0; a < k; ++a) {
                length[a][x] = length[x][a] + 1;
                longest = std::max(longest, length[a][x]);
            }
        }
        return longest;
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
function run(a, k) {
  const L = [...Array(k)].map(() => new Array(k).fill(0)); let m = 0; A.step('Row: remainder before the last one. Column: last remainder.', A.arr('nums', a), A.grid('length', L)); a.forEach((v, i) => { const x = v % k; for (let p = 0; p < k; p++) { L[p][x] = L[x][p] + 1; m = Math.max(m, L[p][x]); } A.step(`${v} has the remainder ${x}: update column ${x} from row ${x}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.grid('length', L, { hl: { ...Object.fromEntries(L.map((_, p) => [`${x},${p}`, 'alt'])), ...Object.fromEntries(L.map((_, p) => [`${p},${x}`, 'ok'])) } }), A.vars({ longest: m })); }); A.step(`Longest: ${m}.`, A.text('Result', m, 'ok'));
}
A.scenario('Three remainders', 'k = 3', () => run([1, 4, 2, 3, 1, 4], 3));
""",
        ),
        dict(
            name='Fix the common remainder',
            idea='Decide first which remainder all neighbouring sums shall have; then one pass is enough.',
            approach=r"""
**One pass per remainder.** For the remainder `r`, a number with remainder `x` can only follow one with `(r - x) mod k`. `best[x]` is the longest valid subsequence that ends with remainder `x`; with a new number it becomes `best[(r - x) mod k] + 1`.

* Time: **O(n · k)** — one pass for each of the `k` remainders.
* Space: **O(k)** — one array.
""",
            code=r"""
class ValidSubsequenceTwo {
public:
    int maximumLength(const std::vector<int>& nums, int k) {
        int longest = 0;
        for (int r = 0; r < k; ++r) {
            std::vector<int> best(k);
            for (int num : nums) {
                int x = num % k;
                best[x] = best[(r - x + k) % k] + 1;
                longest = std::max(longest, best[x]);
            }
        }
        return longest;
    }
};
""",
            trace=r"""
function run(a, k) {
  let m = 0; const X = a.map(x => x % k); A.step(`Only the remainders modulo ${k} matter.`, A.arr('nums', a), A.arr('remainder', X)); for (let r = 0; r < k; r++) { const b = new Array(k).fill(0); X.forEach((x, i) => { const p = (r - x + k) % k; b[x] = b[p] + 1; m = Math.max(m, b[x]); A.step(`Sum remainder ${r}: ${x} follows ${p}, length ${b[x]}.`, A.arr('remainder', X, { hl: { [i]: 'cur' } }), A.arr('best by last remainder', b, { hl: { ...(p !== x ? { [p]: 'alt' } : {}), [x]: 'ok' } }), A.vars({ longest: m })); }); } A.step(`Longest: ${m}.`, A.text('Result', m, 'ok'));
}
A.scenario('Three remainders', 'k = 3', () => run([1, 4, 2, 3, 1, 4], 3));
A.scenario('Alternating', 'k = 2', () => run([1, 2, 3, 4, 5], 2));
""",
        ),
    ],
)
