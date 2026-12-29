"""2401. Longest Nice Subarray"""

PROBLEM = dict(
    num=2401,
    slug='longest-nice-subarray',
    title='Longest Nice Subarray',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
A subarray is nice if the AND of any two of its elements is 0. Return the length of the longest one.

**Example**
```
[1,3,8,48,10]  → 3   ([3,8,48])
[3,1,5,11,13]  → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^9`
""",
    test=r"""
static LongestNiceSubarray solution;

TEST(examples) {
    expectEqual(3, solution.longestNiceSubarray({1, 3, 8, 48, 10}));
    expectEqual(1, solution.longestNiceSubarray({3, 1, 5, 11, 13}));
    expectEqual(4, solution.longestNiceSubarray({8, 1, 2, 4, 7}));
}
""",
    versions=[
        dict(
            name='Extend from each start',
            idea='A nice subarray has at most 30 elements, so extending from every start is cheap.',
            approach=r"""
**Short by nature.** Every element needs a bit of its own and numbers up to `10^9` have 30 bits. So each extension stops after at most 30 steps.

* Time: **O(30 · n)** — up to 30 steps per start.
* Space: **O(1)**
""",
            code=r"""
class LongestNiceSubarray {
public:
    int longestNiceSubarray(const std::vector<int>& nums) {
        int best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            int used = 0, j = i;
            while (j < std::ssize(nums) && (used & nums[j]) == 0) used |= nums[j++];
            best = std::max(best, j - i);
        }
        return best;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a) {
  let b = 0; A.step('Extend from each start until a bit repeats.', A.arr('nums', a), A.arr('binary', a.map(x => x.toString(2)))); a.forEach((_, i) => { let u = 0, j = i; while (j < a.length && !(u & a[j])) u |= a[j++]; b = Math.max(b, j - i); A.step(`From index ${i}: length ${j - i}${j < a.length ? `, then ${a[j]} conflicts` : ', up to the end'}.`, A.arr('nums', a, { range: [i, j - 1], hl: j < a.length ? { [j]: 'bad' } : {} }), A.vars({ 'used bits': u.toString(2), best: b })); }); A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Conflict in the middle', '[1,3,8,48,10]', () => run([1, 3, 8, 48, 10]));
""",
        ),
        dict(
            name='Window with its used bits',
            idea='In a nice subarray no bit occurs twice, so one number holds all used bits.',
            approach=r"""
**OR as a set of bits.** `used` holds all bits of the window. If the next element shares a bit with it, remove elements from the left by XOR until there is no conflict. Then add the element by OR.

* Time: **O(n)** — each element enters and leaves once.
* Space: **O(1)**
""",
            code=r"""
class LongestNiceSubarray {
public:
    int longestNiceSubarray(const std::vector<int>& nums) {
        int used = 0, from = 0, best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            while ((used & nums[i]) != 0) used ^= nums[from++];
            used |= nums[i];
            best = std::max(best, i - from + 1);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  const W = Math.max(...a).toString(2).length, B = x => x.toString(2).padStart(W, '0'); let u = 0, f = 0, b = 0; A.step('Every bit may occur only once in the window.', A.arr('nums', a), A.arr('binary', a.map(B))); a.forEach((x, i) => { const c = u & x, d = []; while (u & x) { d.push(a[f]); u ^= a[f++]; } u |= x; b = Math.max(b, i - f + 1); A.step(`${x} is ${B(x)}: ${c ? `conflict, remove ${d.join(', ')}` : 'no common bit'}.`, A.arr('nums', a, { range: [f, i], hl: { [i]: 'cur' } }), A.arr('binary', a.map(B), { range: [f, i], hl: { [i]: 'cur' } }), A.vars({ 'used bits': B(u), length: i - f + 1, best: b })); }); A.step(`Longest: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Conflict in the middle', '[1,3,8,48,10]', () => run([1, 3, 8, 48, 10]));
A.scenario('Last element conflicts with several', '[8,1,2,4,7]', () => run([8, 1, 2, 4, 7]));
""",
        ),
    ],
)
