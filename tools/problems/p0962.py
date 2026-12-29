"""962. Maximum Width Ramp"""

PROBLEM = dict(
    num=962,
    slug='maximum-width-ramp',
    title='Maximum Width Ramp',
    diff='Medium',
    topic='Monotonic Stack',
    spec=r"""
A ramp is a pair `i < j` with `nums[i] <= nums[j]`; its width is `j - i`. Return the largest width, or 0.

**Example**
```
[6,0,8,2,1,5]         → 4   (0 at 1, 5 at 5)
[9,8,1,0,1,9,4,0,4,1] → 7
```

**Constraints**
* `2 <= nums.length <= 5 * 10^4`
""",
    test=r"""
static MaximumWidthRamp solution;

TEST(examples) {
    expectEqual(4, solution.maxWidthRamp({6, 0, 8, 2, 1, 5}));
    expectEqual(7, solution.maxWidthRamp({9, 8, 1, 0, 1, 9, 4, 0, 4, 1}));
    expectEqual(0, solution.maxWidthRamp({3, 2, 1}));
    expectEqual(1, solution.maxWidthRamp({2, 2}));
}
""",
    versions=[
        dict(
            name='Check all pairs',
            idea='For every start, look for the last end that fits.',
            approach=r"""
**Brute force.** Search from the right for each start and stop at the first fitting value, or as soon as the width cannot beat the best.

* Time: **O(n²)** — all pairs in the worst case.
* Space: **O(1)**
""",
            code=r"""
class MaximumWidthRamp {
public:
    int maxWidthRamp(const std::vector<int>& nums) {
        int best = 0;
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = std::ssize(nums) - 1; j - i > best; --j)
                if (nums[i] <= nums[j]) best = j - i;
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a) {
  let b = 0; A.step('Search the widest partner for every start.', A.arr('nums', a)); a.forEach((x, i) => { let j = a.length - 1; while (j - i > b && a[j] < x) j--; const f = j - i > b; if (f) b = j - i; A.step(f ? `From ${x} at ${i}: ${a[j]} at ${j}, width ${b}.` : `From ${x} at ${i}: nothing wider than ${b}.`, A.arr('nums', a, { hl: { [i]: 'cur', ...(f ? { [j]: 'ok' } : {}) } }), A.vars({ best: b })); }); A.step(`Widest ramp: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Wide ramp', '[6,0,8,2,1,5]', () => run([6, 0, 8, 2, 1, 5]));
""",
        ),
        dict(
            name='Sort the indices by value',
            idea='In order of value, each index pairs with the smallest index seen before.',
            approach=r"""
**Order by value.** After a stable sort by value, every earlier index has a value that is not larger. The best partner for `j` is the smallest index so far.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the indices.
""",
            code=r"""
class MaximumWidthRamp {
public:
    int maxWidthRamp(const std::vector<int>& nums) {
        std::vector<int> order(nums.size());
        for (int i = 0; i < std::ssize(order); ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](int a, int b) { return nums[a] < nums[b]; });
        int best = 0, first = std::ssize(nums);
        for (int j : order) {
            best = std::max(best, j - first);
            first = std::min(first, j);
        }
        return best;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a) {
  const o = a.map((_, i) => i).sort((x, y) => a[x] - a[y]); let b = 0, f = Infinity; A.step('Sort the indices by their values.', A.arr('nums', a), A.arr('indices', o, { noIdx: true })); o.forEach((j, k) => { const t = f === Infinity ? 'the first index' : j > f ? `width ${j} − ${f} = ${j - f}` : `smaller than ${f}: the new smallest index`; b = Math.max(b, f === Infinity ? 0 : j - f); f = Math.min(f, j); A.step(`Index ${j} with value ${a[j]}: ${t}.`, A.arr('nums', a, { hl: { [f]: 'sel', [j]: 'cur' } }), A.arr('indices', o, { noIdx: true, hl: { [k]: 'cur' } }), A.vars({ 'smallest index': f, best: b })); }); A.step(`Widest ramp: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('Wide ramp', '[6,0,8,2,1,5]', () => run([6, 0, 8, 2, 1, 5]));
""",
        ),
        dict(
            name='Stack of possible starts',
            idea='Only elements smaller than everything before them can start a widest ramp.',
            approach=r"""
**Falling stack, then from the right.** Push an index only if its value is smaller than the top; other starts are beaten by an earlier, smaller one. Go through `j` from the right: while the top fits, record the width and pop it. A popped start can never get wider, since later `j` are further left.

* Time: **O(n)** — each index is pushed and popped once.
* Space: **O(n)** — the stack.
""",
            code=r"""
class MaximumWidthRamp {
public:
    int maxWidthRamp(const std::vector<int>& nums) {
        std::stack<int> starts;
        for (int i = 0; i < std::ssize(nums); ++i)
            if (starts.empty() || nums[i] < nums[starts.top()]) starts.push(i);
        int best = 0;
        for (int j = std::ssize(nums) - 1; j > best; --j)
            while (!starts.empty() && nums[starts.top()] <= nums[j]) {
                best = std::max(best, j - starts.top());
                starts.pop();
            }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  const s = []; a.forEach((x, i) => { if (!s.length || x < a[s.at(-1)]) s.push(i); }); let b = 0; const V = h => [A.arr('nums', a, { hl: { ...Object.fromEntries(s.map(i => [i, 'sel'])), ...h } }), A.stack('possible starts', s.map(i => `${a[i]} at ${i}`))]; A.step('Starts: each is smaller than all numbers before it.', V({})); for (let j = a.length - 1; j > b; j--) { const p = []; while (s.length && a[s.at(-1)] <= a[j]) { const i = s.pop(); b = Math.max(b, j - i); p.push(`${j} − ${i} = ${j - i}`); } A.step(p.length ? `${a[j]} fits: ${p.join(', ')}.` : `${a[j]} is smaller than every start left.`, V({ [j]: p.length ? 'ok' : 'bad' }), A.vars({ best: b })); } A.step(b ? `No further end can be wider than ${b}.` : 'There is no ramp.', A.text('Result', b, 'ok'));
}
A.scenario('Wide ramp', '[6,0,8,2,1,5]', () => run([6, 0, 8, 2, 1, 5]));
A.scenario('Two pops at the end', '10 numbers', () => run([9, 8, 1, 0, 1, 9, 4, 0, 4, 1]));
""",
        ),
    ],
)
