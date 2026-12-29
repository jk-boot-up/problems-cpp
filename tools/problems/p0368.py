"""368. Largest Divisible Subset"""

PROBLEM = dict(
    num=368,
    slug='largest-divisible-subset',
    title='Largest Divisible Subset',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
Return the largest subset of the different positive numbers `nums` in which for each pair one number divides the other. Any largest subset is accepted.

**Example**
```
[1,2,3]   → [1,2]   (or [1,3])
[1,2,4,8] → [1,2,4,8]
```

**Constraints**
* `1 <= nums.length <= 1000`, `1 <= nums[i] <= 2 * 10^9`
""",
    test=r"""
static LargestDivisibleSubset solution;

static void check(int size, const std::vector<int>& nums) {
    std::vector<int> out = solution.largestDivisibleSubset(nums);
    expectEqual(size, std::ssize(out));
    std::sort(out.begin(), out.end());
    for (int i = 0; i < size; ++i) {
        expectTrue(std::find(nums.begin(), nums.end(), out[i]) != nums.end());
        for (int j = 0; j < i; ++j) expectEqual(0, out[i] % out[j]);
    }
}

TEST(examples) {
    check(2, {1, 2, 3});
    check(4, {1, 2, 4, 8});
    check(1, {7});
    check(4, {3, 4, 16, 8, 2});
    check(6, {9, 18, 54, 90, 108, 180, 360, 540, 720});
}
""",
    versions=[
        dict(
            name='Take or skip',
            idea='Go through the sorted numbers and decide for each whether it joins the chain.',
            approach=r"""
**Backtracking.** A number can join if the last one chosen divides it. Try both possibilities and keep the largest set. A branch that cannot beat the best size any more is cut off.

* Time: **O(2^n)** — two choices per number in the worst case.
* Space: **O(n)** — the current set and recursion.
""",
            code=r"""
class LargestDivisibleSubset {
    std::vector<int> best;

public:
    std::vector<int> largestDivisibleSubset(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        best = {};
        std::vector<int> chain;
        choose(nums, 0, chain);
        return best;
    }

private:
    void choose(const std::vector<int>& nums, int i, std::vector<int>& chain) {
        if (std::ssize(chain) > std::ssize(best)) best = chain;
        if (i == std::ssize(nums) || std::ssize(chain) + std::ssize(nums) - i <= std::ssize(best)) return;
        if (chain.empty() || nums[i] % chain.back() == 0) {
            chain.push_back(nums[i]);
            choose(nums, i + 1, chain);
            chain.pop_back();
        }
        choose(nums, i + 1, chain);
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a) {
  a = a.slice().sort((x, y) => x - y); let b = []; A.step('Sort, then take or skip each number.', A.arr('nums', a)); (function f(i, c) { if (c.length > b.length) { b = c.slice(); A.step(`New best chain: ${b.map(j => a[j]).join(', ')}.`, A.arr('nums', a, { hl: Object.fromEntries(c.map(j => [j, 'ok'])) }), A.vars({ size: b.length })); } if (i === a.length) return; if (c.length + a.length - i <= b.length) { A.step(`Chain ${c.map(j => a[j]).join(', ') || 'empty'}: ${a.length - i} numbers left cannot beat ${b.length}. Stop.`, A.arr('nums', a, { hl: Object.fromEntries(c.map(j => [j, 'sel'])) })); return; } if (!c.length || a[i] % a[c.at(-1)] === 0) f(i + 1, [...c, i]); f(i + 1, c); })(0, []); A.step(`Largest subset: ${b.length} numbers.`, A.arr('Result', b.map(j => a[j])));
}
A.scenario('Powers and others', '[3,4,16,8,2]', () => run([3, 4, 16, 8, 2]));
""",
        ),
        dict(
            name='Sort and chain divisors',
            idea='In sorted order, a number only has to be divisible by the last one of a chain.',
            approach=r"""
**Longest chain.** After sorting, if `x` is divisible by the largest number of a set, it is divisible by all others too. `size[i]` is the longest chain ending at `i`; `before[i]` remembers the previous element so that the chain can be read back.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — two arrays.
""",
            code=r"""
class LargestDivisibleSubset {
public:
    std::vector<int> largestDivisibleSubset(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        int n = std::ssize(nums), last = 0;
        std::vector<int> size(n), before(n, -1);
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < i; ++j) {
                if (nums[i] % nums[j] != 0 || size[j] + 1 <= size[i]) continue;
                size[i] = size[j] + 1;
                before[i] = j;
            }
            if (size[i] > size[last]) last = i;
        }
        std::vector<int> out;
        for (int i = last; i >= 0; i = before[i]) out.push_back(nums[i]);
        std::reverse(out.begin(), out.end());
        return out;
    }
};
""",
            trace=r"""
function run(a) {
  a = a.slice().sort((x, y) => x - y); const n = a.length, s = a.map(() => 1), p = a.map(() => -1); let l = 0; A.step('Sort the numbers.', A.arr('nums', a)); a.forEach((x, i) => { const d = []; for (let j = 0; j < i; j++) if (x % a[j] === 0) { d.push(j); if (s[j] + 1 > s[i]) { s[i] = s[j] + 1; p[i] = j; } } if (s[i] > s[l]) l = i; A.step(d.length ? `${x} is divisible by ${d.map(j => a[j]).join(', ')}. The longest chain continues ${a[p[i]]}: length ${s[i]}.` : `${x} has no divisor before it: length 1.`, A.arr('nums', a, { hl: { ...Object.fromEntries(d.map(j => [j, 'sel'])), ...(p[i] >= 0 ? { [p[i]]: 'ok' } : {}), [i]: 'cur' } }), A.arr('length', s.slice(0, i + 1))); }); const o = []; for (let i = l; i >= 0; i = p[i]) o.unshift(i); A.step('Read the longest chain backwards.', A.arr('nums', a, { hl: Object.fromEntries(o.map(i => [i, 'ok'])) }), A.arr('Result', o.map(i => a[i])));
}
A.scenario('Powers and others', '[3,4,16,8,2]', () => run([3, 4, 16, 8, 2]));
A.scenario('Two possible chains', '[1,2,3,6,9,18]', () => run([1, 2, 3, 6, 9, 18]));
""",
        ),
    ],
)
