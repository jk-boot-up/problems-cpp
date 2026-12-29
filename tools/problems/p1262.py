"""1262. Greatest Sum Divisible by Three"""

PROBLEM = dict(
    num=1262,
    slug='greatest-sum-divisible-by-three',
    title='Greatest Sum Divisible by Three',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
Return the largest sum of elements of `nums` that is divisible by three (0 if nothing fits).

**Example**
```
[3,6,5,1,8] → 18
[4]         → 0
[1,2,3,4,4] → 12
```

**Constraints**
* `1 <= nums.length <= 4 * 10^4`
""",
    test=r"""
static GreatestSumDivisibleByThree solution;

TEST(examples) {
    expectEqual(18, solution.maxSumDivThree({3, 6, 5, 1, 8}));
    expectEqual(0, solution.maxSumDivThree({4}));
    expectEqual(12, solution.maxSumDivThree({1, 2, 3, 4, 4}));
    expectEqual(15, solution.maxSumDivThree({2, 6, 2, 2, 7}));
}
""",
    versions=[
        dict(
            name='Remove as little as possible',
            idea='Take everything, then repair the remainder with the smallest suitable numbers.',
            approach=r"""
**Greedy.** If the total leaves remainder `r`, remove either the smallest number with remainder `r`, or the two smallest with remainder `3 - r`. Track the two smallest numbers for both remainders.

* Time: **O(n)** — one pass.
* Space: **O(1)** — four values.
""",
            code=r"""
class GreatestSumDivisibleByThree {
public:
    int maxSumDivThree(const std::vector<int>& nums) {
        int none = 100'000, sum = 0;
        std::vector<std::vector<int>> small = {{none, none}, {none, none}, {none, none}};
        for (int x : nums) {
            sum += x;
            std::vector<int>& s = small[x % 3];
            if (x < s[0]) {
                s[1] = s[0];
                s[0] = x;
            } else if (x < s[1]) s[1] = x;
        }
        int r = sum % 3;
        if (r == 0) return sum;
        return std::max(0, sum - std::min(small[r][0], small[3 - r][0] + small[3 - r][1]));
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a) {
  const s = a.reduce((x, y) => x + y), r = s % 3; A.step(`The sum of all is ${s}, remainder ${r}.`, A.arr('nums', a), A.arr('remainders', a.map(x => x % 3))); if (!r) { A.step('Nothing has to be removed.', A.text('Result', s, 'ok')); return; } const o = a.filter(x => x % 3 === r).sort((x, y) => x - y), t = a.filter(x => x % 3 === 3 - r).sort((x, y) => x - y); A.step(`Remove one number with remainder ${r}: ${o.length ? `the smallest is ${o[0]}` : 'there is none'}.`, A.arr(`remainder ${r}`, o, { noIdx: true, hl: { 0: 'cur' } })); A.step(`Or two numbers with remainder ${3 - r}: ${t.length > 1 ? `${t[0]} + ${t[1]} = ${t[0] + t[1]}` : 'there are not enough'}.`, A.arr(`remainder ${3 - r}`, t, { noIdx: true, hl: { 0: 'cur', 1: 'cur' } })); const m = Math.min(o[0] ?? Infinity, t.length > 1 ? t[0] + t[1] : Infinity); A.step(`The cheaper way costs ${m}.`, A.vars({ sum: s, remove: m })); A.step(`${s} − ${m} = ${s - m}.`, A.text('Result', s - m, 'ok'));
}
A.scenario('Two ways to repair', '[2,6,2,2,7]', () => run([2, 6, 2, 2, 7]));
A.scenario('Leave out one number', '[3,6,5,1,8]', () => run([3, 6, 5, 1, 8]));
""",
        ),
        dict(
            name='Best sum per remainder',
            idea='Keep the largest sum for each remainder modulo 3 and extend it by every number.',
            approach=r"""
**Three states.** `best[r]` is the largest sum with remainder `r`, impossible ones start very low. Each number can be added to all three old sums, which leads to the remainder `(r + x) % 3`.

* Time: **O(n)** — three updates per number.
* Space: **O(1)** — three values.
""",
            code=r"""
class GreatestSumDivisibleByThree {
public:
    int maxSumDivThree(const std::vector<int>& nums) {
        int none = -1'000'000'000;
        std::vector<int> best = {0, none, none};
        for (int x : nums) {
            std::vector<int> next = best;
            for (int r = 0; r < 3; ++r) next[(r + x) % 3] = std::max(next[(r + x) % 3], best[r] + x);
            best = std::move(next);
        }
        return best[0];
    }
};
""",
            trace=r"""
function run(a) {
  let b = [0, -Infinity, -Infinity]; const S = r => r.map(x => (x === -Infinity ? '–' : x)); A.step('Only the empty sum exists.', A.arr('nums', a), A.arr('best sum for remainder 0, 1, 2', S(b))); a.forEach((x, i) => { const n = b.slice(), hl = {}; b.forEach((s, r) => { const t = (((s + x) % 3) + 3) % 3; if (s > -Infinity && s + x > n[t]) { n[t] = s + x; hl[t] = 'ok'; } }); b = n; A.step(`Try to add ${x}: ${Object.keys(hl).length ? `better for remainder ${Object.keys(hl).join(', ')}` : 'nothing improves'}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('best sum for remainder 0, 1, 2', S(b), { hl })); }); A.step(`Largest sum: ${b[0]}.`, A.text('Result', b[0], 'ok'));
}
A.scenario('Leave out one number', '[3,6,5,1,8]', () => run([3, 6, 5, 1, 8]));
A.scenario('Several remainders', '[1,2,3,4,4]', () => run([1, 2, 3, 4, 4]));
""",
        ),
    ],
)
