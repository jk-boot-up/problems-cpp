"""3314. Construct the Minimum Bitwise Array I"""

PROBLEM = dict(
    num=3314,
    slug='construct-the-minimum-bitwise-array-i',
    title='Construct the Minimum Bitwise Array I',
    diff='Easy',
    topic='Bit Manipulation',
    spec=r"""
For each prime `p` in `nums`, find the smallest `x` with `x OR (x + 1) == p`, or -1 if there is none.

**Example**
```
[2,3,5,7]  → [-1,1,4,3]
[11,13,31] → [9,12,15]
```

**Constraints**
* up to `100` primes up to `1000`
""",
    test=r"""
static MinimumBitwiseArray solution;

TEST(examples) {
    expectEqual({-1, 1, 4, 3}, solution.minBitwiseArray({2, 3, 5, 7}));
    expectEqual({9, 12, 15}, solution.minBitwiseArray({11, 13, 31}));
    expectEqual({975}, solution.minBitwiseArray({991}));
}
""",
    versions=[
        dict(
            name='Try all smaller numbers',
            idea='Test x = 1, 2, 3, … until the OR fits.',
            approach=r"""
**Brute force.** The first hit is the smallest one.

* Time: **O(n · V)** — up to `V = 1000` tests per number.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class MinimumBitwiseArray {
public:
    std::vector<int> minBitwiseArray(const std::vector<int>& nums) {
        std::vector<int> out(nums.size());
        for (int i = 0; i < std::ssize(out); ++i) {
            int x = 1;
            while (x < nums[i] && (x | (x + 1)) != nums[i]) ++x;
            out[i] = x < nums[i] ? x : -1;
        }
        return out;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(N) {
  const O = N.map(() => ''); A.step('Count up for each number.', A.arr('nums', N)); N.forEach((p, i) => { let x = 1; const R = []; while (x < p && (x | (x + 1)) !== p) { R.push(x | (x + 1)); x++; } O[i] = x < p ? x : -1; if (x < p) R.push(p); A.step(x < p ? `${p}: x = ${x} is the first hit.` : `${p}: no x fits.`, A.arr('nums', N, { hl: { [i]: 'cur' } }), A.arr('x OR (x + 1) for x = 1, 2, …', R, { noIdx: true, hl: x < p ? { [R.length - 1]: 'ok' } : {} }), A.arr('answer', O)); }); A.step('Done.', A.arr('Result', O));
}
A.scenario('Small primes', '[2,3,5,7]', () => run([2, 3, 5, 7]));
""",
        ),
        dict(
            name='Clear one bit',
            idea='x OR (x + 1) sets the lowest zero of x, so take one bit away again, as high as possible.',
            approach=r"""
**Ones at the end.** `x + 1` turns the ones at the end of `x` into zeros and the lowest zero into a one; the OR just fills this zero. So `x` is `p` with one bit removed from its block of ones at the end. Removing the highest bit of this block gives the smallest `x`. With `low = ~p & (p + 1)`, the lowest zero of `p`, this bit is `low / 2`. Only 2 has no 1 at the end.

* Time: **O(n)** — constant work per number.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class MinimumBitwiseArray {
public:
    std::vector<int> minBitwiseArray(const std::vector<int>& nums) {
        std::vector<int> out(nums.size());
        for (int i = 0; i < std::ssize(out); ++i) {
            int p = nums[i], low = ~p & (p + 1);
            out[i] = p == 2 ? -1 : p - low / 2;
        }
        return out;
    }
};
""",
            trace=r"""
function run(N) {
  const w = Math.max(...N).toString(2).length, B = x => x.toString(2).padStart(w, '0'), O = N.map(() => ''); A.step('Look at the ones at the end of each number.', A.arr('nums', N)); N.forEach((p, i) => { const b = B(p); if (p === 2) O[i] = -1; else { let k = w - 1; while (k > 0 && b[k - 1] === '1') k--; O[i] = p - 2 ** (w - 1 - k); A.step(`${p} is ${b}: remove the highest one of the block at the end.`, A.chars('p', b, { hl: { ...Object.fromEntries([...Array(w - k).keys()].map(j => [k + j, 'alt'])), [k]: 'bad' } })); } A.step(p === 2 ? '2 ends with 0: impossible.' : `x = ${O[i]}: ${B(O[i])} OR ${B(O[i] + 1)} = ${b}.`, A.arr('nums', N, { hl: { [i]: 'cur' } }), A.arr('answer', O, { hl: { [i]: p === 2 ? 'bad' : 'ok' } })); }); A.step('Done.', A.arr('Result', O));
}
A.scenario('Small primes', '[2,3,5,7]', () => run([2, 3, 5, 7]));
A.scenario('Longer blocks', '[11,23,31]', () => run([11, 23, 31]));
""",
        ),
    ],
)
