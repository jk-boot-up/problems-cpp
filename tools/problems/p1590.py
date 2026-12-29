"""1590. Make Sum Divisible by P"""

PROBLEM = dict(
    num=1590,
    slug='make-sum-divisible-by-p',
    title='Make Sum Divisible by P',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
Remove the shortest subarray (possibly empty, but not the whole array) so that the sum of the rest is divisible by `p`. Return its length or -1.

**Example**
```
[3,1,4,2], p = 6 → 1   (remove 4)
[6,3,5,2], p = 9 → 2   (remove 5, 2)
[1,2,3], p = 3   → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= p <= 10^9`
""",
    test=r"""
static SumDivisibleByP solution;

TEST(examples) {
    expectEqual(1, solution.minSubarray({3, 1, 4, 2}, 6));
    expectEqual(2, solution.minSubarray({6, 3, 5, 2}, 9));
    expectEqual(0, solution.minSubarray({1, 2, 3}, 3));
    expectEqual(-1, solution.minSubarray({1, 2, 3}, 7));
    expectEqual(0, solution.minSubarray({1000000000, 1000000000, 1000000000}, 3));
}
""",
    versions=[
        dict(
            name='Try all parts by length',
            idea='Slide a window of each length and test the remainder.',
            approach=r"""
**Brute force.** Start with length 1 and stop at the first window with the right remainder.

* Time: **O(n²)** — a pass for each length.
* Space: **O(1)**
""",
            code=r"""
class SumDivisibleByP {
public:
    int minSubarray(const std::vector<int>& nums, int p) {
        long long total = 0;
        for (int x : nums) total += x;
        if (total % p == 0) return 0;
        for (int length = 1; length < std::ssize(nums); ++length) {
            long long part = 0;
            for (int i = 0; i < std::ssize(nums); ++i) {
                part += nums[i];
                if (i >= length) part -= nums[i - length];
                if (i >= length - 1 && (total - part) % p == 0) return length;
            }
        }
        return -1;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, p) {
  const t = a.reduce((x, y) => x + y); A.step(`Sum ${t}, remainder ${t % p}.`, A.arr('nums', a), A.vars({ p })); for (let l = 1; l < a.length; l++) for (let i = 0; i + l <= a.length; i++) { const r = t - a.slice(i, i + l).reduce((x, y) => x + y), o = r % p === 0; A.step(`Without ${a.slice(i, i + l).join(', ')}: ${r}, remainder ${r % p}.`, A.arr('nums', a, { hl: Object.fromEntries([...Array(l).keys()].map(j => [i + j, o ? 'ok' : 'bad'])) })); if (o) { A.step(`Shortest part: ${l}.`, A.text('Result', l, 'ok')); return; } } A.step('Impossible.', A.text('Result', -1, 'bad'));
}
A.scenario('Two elements', 'p = 9', () => run([6, 3, 5, 2], 9));
""",
        ),
        dict(
            name='Last position of each remainder',
            idea='The removed part must have the same remainder as the whole sum.',
            approach=r"""
**Prefix remainders.** Let `r` be the remainder of the total. If the prefix up to the end of the removed part has the remainder `x`, the prefix before it must have `(x - r) mod p`. A map stores the last position of every remainder; the latest gives the shortest part.

* Time: **O(n)** — one pass with a map lookup.
* Space: **O(n)** — up to `n` remainders.
""",
            code=r"""
class SumDivisibleByP {
public:
    int minSubarray(const std::vector<int>& nums, int p) {
        int target = 0, prefix = 0, best = std::ssize(nums);
        for (int x : nums) target = static_cast<int>((static_cast<long long>(target) + x) % p);
        if (target == 0) return 0;
        MyHashMap<int, int> last;
        last[0] = -1;
        for (int i = 0; i < std::ssize(nums); ++i) {
            prefix = static_cast<int>((static_cast<long long>(prefix) + nums[i]) % p);
            std::optional<int> before = last.get((prefix - target + p) % p);
            if (before.has_value()) best = std::min(best, i - (*before));
            last[prefix] = i;
        }
        return best == std::ssize(nums) ? -1 : best;
    }
};
""",
            trace=r"""
function run(a, p) {
  const t = a.reduce((x, y) => x + y) % p, L = { 0: -1 }; let s = 0, b = a.length; A.step(`The total has the remainder ${t} when divided by ${p}.`, A.arr('nums', a), A.vars({ p, target: t })); if (!t) { A.step('Already divisible: remove nothing.', A.text('Result', 0, 'ok')); return; } a.forEach((x, i) => { s = (s + x) % p; const q = (s - t + p) % p, k = L[q]; if (k !== undefined) b = Math.min(b, i - k); A.step(`Prefix remainder ${s}: look for ${q}${k === undefined ? ', not seen' : `, last seen ${k < 0 ? 'before the start' : `at ${k}`}: length ${i - k}`}.`, A.arr('nums', a, { hl: { ...(k !== undefined ? Object.fromEntries([...Array(i - k).keys()].map(j => [i - j, 'ok'])) : { [i]: 'cur' }) } }), A.map('last position of remainder', L), A.vars({ best: b })); L[s] = i; }); const o = b < a.length; A.step(o ? `Shortest part: ${b}.` : 'Only the whole array would work.', A.text('Result', o ? b : -1, o ? 'ok' : 'bad'));
}
A.scenario('Two elements', 'p = 9', () => run([6, 3, 5, 2], 9));
A.scenario('Impossible', 'p = 7', () => run([1, 2, 3], 7));
""",
        ),
    ],
)
