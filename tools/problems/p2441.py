"""2441. Largest Positive Integer That Exists With Its Negative"""

PROBLEM = dict(
    num=2441,
    slug='largest-positive-integer-that-exists-with-its-negative',
    title='Largest Positive Integer That Exists With Its Negative',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
Return the largest positive `k` for which both `k` and `-k` are in `nums`, or `-1`. There is no 0 in the array.

**Example**
```
[-1,2,-3,3]      → 3
[-1,10,6,7,-7,1] → 7
[-10,8,6,7,-2,-3] → -1
```

**Constraints**
* up to `1000` numbers from `-1000` to `1000`
""",
    test=r"""
static LargestWithNegative solution;

TEST(examples) {
    expectEqual(3, solution.findMaxK({-1, 2, -3, 3}));
    expectEqual(7, solution.findMaxK({-1, 10, 6, 7, -7, 1}));
    expectEqual(-1, solution.findMaxK({-10, 8, 6, 7, -2, -3}));
    expectEqual(1, solution.findMaxK({1, 1, -1}));
}
""",
    versions=[
        dict(
            name='Compare all pairs',
            idea='Test each pair for a sum of 0.',
            approach=r"""
**Brute force.** Two numbers are opposite if their sum is 0; a 0 does not occur.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**
""",
            code=r"""
class LargestWithNegative {
public:
    int findMaxK(const std::vector<int>& nums) {
        int best = -1;
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = 0; j < i; ++j)
                if (nums[i] + nums[j] == 0) best = std::max(best, std::abs(nums[i]));
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let b = -1; A.step('Compare each pair.', A.arr('nums', a)); for (let i = 1; i < a.length; i++) for (let j = 0; j < i; j++) { const o = a[i] + a[j] === 0; if (o) b = Math.max(b, Math.abs(a[i])); A.step(`${a[j]} and ${a[i]}: ${o ? 'opposite' : 'not opposite'}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'cur', [j]: o ? 'ok' : 'cur' } }), A.vars({ best: b })); } A.step(b < 0 ? 'No such pair.' : `Largest pair: ${b} and −${b}.`, A.text('Result', b, b < 0 ? 'bad' : 'ok'));
}
A.scenario('One pair', '4 numbers', () => run([-1, 2, -3, 3]));
""",
        ),
        dict(
            name='Sort and close in',
            idea='Compare the smallest and the largest number and move the one that is too far out.',
            approach=r"""
**Two pointers.** If the sum is negative, the left number has no partner; if it is positive, the right one has none. The first hit has the largest absolute value.

* Time: **O(n log n)** — sorting; the pointers take O(n).
* Space: **O(n)** — the sorted copy.
""",
            code=r"""
class LargestWithNegative {
public:
    int findMaxK(const std::vector<int>& nums) {
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        int left = 0, right = std::ssize(sorted) - 1;
        while (left < right) {
            int sum = sorted[left] + sorted[right];
            if (sum == 0) return sorted[right];
            if (sum < 0) ++left;
            else --right;
        }
        return -1;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a) {
  A.step('The numbers.', A.arr('nums', a)); const s = a.slice().sort((x, y) => x - y); let l = 0, r = s.length - 1; A.step('Sort them.', A.arr('sorted', s)); while (l < r) { const t = s[l] + s[r]; A.step(`${s[l]} + ${s[r]} = ${t}: ${t ? (t < 0 ? `${s[l]} has no partner` : `${s[r]} has no partner`) : 'found'}.`, A.arr('sorted', s, { range: [l, r], hl: { [l]: t ? (t < 0 ? 'bad' : 'cur') : 'ok', [r]: t ? (t > 0 ? 'bad' : 'cur') : 'ok' } })); if (!t) { A.step(`Largest pair: ${s[r]}.`, A.text('Result', s[r], 'ok')); return; } if (t < 0) l++; else r--; } A.step('No such pair.', A.text('Result', -1, 'bad'));
}
A.scenario('Two pairs', '6 numbers', () => run([-1, 10, 6, 7, -7, 1]));
A.scenario('No pair', '6 numbers', () => run([-10, 8, 6, 7, -2, -3]));
""",
        ),
        dict(
            name='Set of seen numbers',
            idea='When a number arrives, check whether its opposite was already seen.',
            approach=r"""
**One pass.** The later one of the two finds the earlier one in the set. The answer is the largest absolute value among all hits.

* Time: **O(n)** — one lookup per number.
* Space: **O(n)** — the set.
""",
            code=r"""
class LargestWithNegative {
public:
    int findMaxK(const std::vector<int>& nums) {
        MyHashSet<int> seen;
        int best = -1;
        for (int x : nums) {
            if (seen.contains(-x)) best = std::max(best, std::abs(x));
            seen.insert(x);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  const S = new Set(); let b = -1; A.step('Look for the opposite of each number.', A.arr('nums', a)); a.forEach((x, i) => { const o = S.has(-x); if (o) b = Math.max(b, Math.abs(x)); S.add(x); A.step(`${x}: ${-x} ${o ? 'was already seen' : 'was not seen yet'}.`, A.arr('nums', a, { hl: { ...(o ? { [a.indexOf(-x)]: 'ok' } : {}), [i]: o ? 'ok' : 'cur' } }), A.hashTable('seen', S, { hl: o ? -x : x }), A.vars({ best: b })); }); A.step(b < 0 ? 'No such pair.' : `Largest pair: ${b} and −${b}.`, A.text('Result', b, b < 0 ? 'bad' : 'ok'));
}
A.scenario('Two pairs', '6 numbers', () => run([-1, 10, 6, 7, -7, 1]));
A.scenario('No pair', '6 numbers', () => run([-10, 8, 6, 7, -2, -3]));
""",
        ),
    ],
)
