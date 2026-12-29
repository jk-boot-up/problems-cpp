"""1695. Maximum Erasure Value"""

PROBLEM = dict(
    num=1695,
    slug='maximum-erasure-value',
    title='Maximum Erasure Value',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Return the largest sum of a subarray whose elements are all different.

**Example**
```
[4,2,4,5,6]         → 17   (2 + 4 + 5 + 6)
[5,2,1,2,5,2,1,2,5] → 8
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^4`
""",
    test=r"""
static MaximumErasureValue solution;

TEST(examples) {
    expectEqual(17, solution.maximumUniqueSubarray({4, 2, 4, 5, 6}));
    expectEqual(8, solution.maximumUniqueSubarray({5, 2, 1, 2, 5, 2, 1, 2, 5}));
    expectEqual(7, solution.maximumUniqueSubarray({7, 7}));
}
""",
    versions=[
        dict(
            name='Start at every index',
            idea='Extend from each start until a value repeats.',
            approach=r"""
**Brute force.** A new set for each start.

* Time: **O(n²)** — up to `n` elements per start.
* Space: **O(n)** — the set.
""",
            code=r"""
class MaximumErasureValue {
public:
    int maximumUniqueSubarray(const std::vector<int>& nums) {
        int best = 0;
        for (int from = 0; from < std::ssize(nums); ++from) {
            MyHashSet<int> seen;
            int sum = 0;
            for (int i = from; i < std::ssize(nums) && !seen.contains(nums[i]); ++i) {
                seen.insert(nums[i]);
                sum += nums[i];
            }
            best = std::max(best, sum);
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  let b = 0; A.step('Extend from every start.', A.arr('nums', a)); a.forEach((_, f) => { const S = new Set(); let i = f, s = 0; while (i < a.length && !S.has(a[i])) { S.add(a[i]); s += a[i++]; } b = Math.max(b, s); A.step(`From index ${f}: sum ${s}${i < a.length ? `, then ${a[i]} repeats` : ', up to the end'}.`, A.arr('nums', a, { range: [f, i - 1], hl: i < a.length ? { [i]: 'bad' } : {} }), A.vars({ best: b })); }); A.step(`Largest sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One repetition', '[4,2,4,5,6]', () => run([4, 2, 4, 5, 6]));
""",
        ),
        dict(
            name='Jump with last positions',
            idea='Prefix sums and the last position of each value make single removals unnecessary.',
            approach=r"""
**Direct jump.** The start moves at once behind the last occurrence of the current value. The sum is a difference of two prefix sums.

* Time: **O(n)** — constant work per element.
* Space: **O(n + V)** — prefix sums and positions for `V = 10^4` values.
""",
            code=r"""
class MaximumErasureValue {
public:
    int maximumUniqueSubarray(const std::vector<int>& nums) {
        std::vector<int> prefix(nums.size() + 1);
        std::vector<int> after(10'001);
        int best = 0, from = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            prefix[i + 1] = prefix[i] + nums[i];
            from = std::max(from, after[nums[i]]);
            best = std::max(best, prefix[i + 1] - prefix[from]);
            after[nums[i]] = i + 1;
        }
        return best;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const p = [0], L = {}; let b = 0, f = 0; A.step('Keep prefix sums and the last position of each value.', A.arr('nums', a)); a.forEach((x, i) => { p.push(p[i] + x); const o = f; f = Math.max(f, (L[x] ?? -1) + 1); const s = p[i + 1] - p[f]; b = Math.max(b, s); A.step(`${f > o ? `${x} was at ${L[x]}: jump to ${f}. ` : ''}${p[i + 1]} − ${p[f]} = ${s}.`, A.arr('nums', a, { range: [f, i], hl: { [i]: 'cur' } }), A.arr('prefix', p, { hl: { [i + 1]: 'ok', [f]: 'alt' } }), A.vars({ best: b })); L[x] = i; }); A.step(`Largest sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One repetition', '[4,2,4,5,6]', () => run([4, 2, 4, 5, 6]));
""",
        ),
        dict(
            name='Longest window without repetition by sum',
            idea='All numbers are positive, so for every right end the longest valid window has the largest sum.',
            approach=r"""
**Set of the window.** Before adding an element, remove elements on the left until it is no longer in the set.

* Time: **O(n)** — each element is added and removed at most once.
* Space: **O(n)** — the set.
""",
            code=r"""
class MaximumErasureValue {
public:
    int maximumUniqueSubarray(const std::vector<int>& nums) {
        MyHashSet<int> window;
        int sum = 0, best = 0, from = 0;
        for (int x : nums) {
            while (window.contains(x)) {
                window.erase(nums[from]);
                sum -= nums[from++];
            }
            window.insert(x);
            sum += x;
            best = std::max(best, sum);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  const S = new Set(); let s = 0, b = 0, f = 0; A.step('Grow the window to the right.', A.arr('nums', a)); a.forEach((x, i) => { const d = []; while (S.has(x)) { S.delete(a[f]); d.push(a[f]); s -= a[f++]; } S.add(x); s += x; b = Math.max(b, s); A.step(`${d.length ? `${x} is in the window: remove ${d.join(', ')}. ` : ''}Add ${x}: sum ${s}.`, A.arr('nums', a, { range: [f, i], hl: { [i]: s === b ? 'ok' : 'cur' } }), A.hashTable('window', S, { hl: x }), A.vars({ sum: s, best: b })); }); A.step(`Largest sum: ${b}.`, A.text('Result', b, 'ok'));
}
A.scenario('One repetition', '[4,2,4,5,6]', () => run([4, 2, 4, 5, 6]));
A.scenario('Many repetitions', '9 numbers', () => run([5, 2, 1, 2, 5, 2, 1, 2, 5]));
""",
        ),
    ],
)
