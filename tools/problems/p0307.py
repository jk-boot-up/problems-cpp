"""307. Range Sum Query - Mutable"""

PROBLEM = dict(
    num=307,
    slug='range-sum-query-mutable',
    title='Range Sum Query - Mutable',
    diff='Medium',
    topic='Fenwick Tree',
    spec=r"""
Implement `NumArray` supporting both updates and range sums:

* `NumArray(vector<int> nums)`
* `void update(int index, int val)` — set `nums[index] = val`.
* `int sumRange(int left, int right)` — the sum of `nums[left..right]`.

**Example**
```
nums = [1,3,5]
sumRange(0,2) → 9, update(1,2), sumRange(0,2) → 8
```

**Constraints**
* `1 <= nums.length <= 3 * 10^4`, up to `3 * 10^4` calls
""",
    test=r"""
TEST(example) {
    NumArray a({1, 3, 5});
    expectEqual(9, a.sumRange(0, 2));
    a.update(1, 2);
    expectEqual(8, a.sumRange(0, 2));
    expectEqual(2, a.sumRange(1, 1));
}

TEST(matchesBruteForce) {
    Random rnd(7);
    std::vector<int> ref(50);
    for (int i = 0; i < std::ssize(ref); ++i) ref[i] = rnd.nextInt(201) - 100;
    NumArray a(ref);
    for (int step = 0; step < 2000; ++step) {
        if (rnd.nextBoolean()) {
            int i = rnd.nextInt(static_cast<int>(ref.size())), v = rnd.nextInt(201) - 100;
            ref[i] = v;
            a.update(i, v);
        } else {
            int l = rnd.nextInt(static_cast<int>(ref.size())), r = l + rnd.nextInt(static_cast<int>(ref.size()) - l),
                s = 0;
            for (int i = l; i <= r; ++i) s += ref[i];
            expectEqual(s, a.sumRange(l, r));
        }
    }
}
""",
    versions=[
        dict(
            name='Plain array, sum on demand',
            idea='Updates are a single assignment; a range sum loops over the range.',
            approach=r"""
**Direct.** Store the array. `update` assigns one cell; `sumRange` adds up `right - left + 1` cells.

* Time: **O(n)** — per query (updates are O(1)).
* Space: **O(n)** — the array copy.
""",
            code=r"""
class NumArray {
    std::vector<int> values;

public:
    explicit NumArray(const std::vector<int>& nums) { values = nums; }

    void update(int index, int val) { values[index] = val; }

    int sumRange(int left, int right) {
        int s = 0;
        for (int i = left; i <= right; ++i) s += values[i];
        return s;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(nums) {
  A.step('Keep the numbers as they are.', A.arr('nums', nums));
  let s = 0; for (let i = 0; i < nums.length; i++) s += nums[i];
  A.step(`sumRange(0, ${nums.length - 1}) loops over every cell: ${s}.`, A.arr('nums', nums, { range: [0, nums.length - 1] }), A.vars({ sum: s }));
  nums[1] = 2;
  A.step('update(1, 2) is a single write.', A.arr('nums', nums, { hl: { 1: 'cur' } }));
  s = nums.reduce((a, b) => a + b, 0);
  A.step(`sumRange again loops over every cell: ${s}. Many large queries make this slow.`, A.arr('nums', nums, { range: [0, nums.length - 1] }), A.text('Result', s, 'ok'));
}
A.scenario('Example', '[1,3,5]', () => run([1, 3, 5]));
""",
        ),
        dict(
            name='Fenwick (binary indexed) tree',
            idea='A Fenwick tree stores partial sums over power-of-two blocks, so both update and prefix sum take log n steps.',
            approach=r"""
**Fenwick tree.** Slot `i` (1-based) stores the sum of the `i & -i` elements ending at `i`. A prefix sum walks `i -= i & -i`, collecting
at most `log n` slots; an update by `delta` walks `i += i & -i`, touching every slot that covers that index. A range sum is the difference
of two prefix sums. Keep a copy of the values to turn `update` into a delta.

* Time: **O(log n)** — per update or query.
* Space: **O(n)** — the tree.
""",
            code=r"""
class NumArray {
    std::vector<int> values;
    std::vector<int> tree;

public:
    explicit NumArray(const std::vector<int>& nums) {
        values = nums;
        tree = std::vector<int>(nums.size() + 1);
        for (int i = 0; i < std::ssize(nums); ++i) add(i + 1, nums[i]);
    }

private:
    void add(int i, int delta) {
        for (; i < std::ssize(tree); i += i & -i) tree[i] += delta;
    }

    int prefix(int i) {
        int s = 0;
        for (; i > 0; i -= i & -i) s += tree[i];
        return s;
    }

public:
    void update(int index, int val) {
        add(index + 1, val - values[index]);
        values[index] = val;
    }

    int sumRange(int left, int right) { return prefix(right + 1) - prefix(left); }
};
""",
            trace=r"""
function run(nums) {
  const n = nums.length, t = new Array(n + 1).fill(0), lab = Array.from({ length: n + 1 }, (_, i) => (i ? `${i - (i & -i) + 1}..${i}` : '—'));
  const add = (i, d) => { const touched = []; for (; i <= n; i += i & -i) { t[i] += d; touched.push(i); } return touched; };
  nums.forEach((v, i) => add(i + 1, v));
  A.step('Slot i holds the sum of the (i & −i) elements ending at i. The labels show which positions each slot covers (1-based).', A.arr('nums (1-based)', [0, ...nums]), A.arr('tree', t), A.arr('covers', lab));
  const prefix = i => { let s = 0; const used = []; for (; i > 0; i -= i & -i) { s += t[i]; used.push(i); } return [s, used]; };
  let [s, used] = prefix(n);
  A.step(`Sum of all ${n}: add slots ${used.join(', ')} (strip the lowest bit each time) = ${s}.`, A.arr('tree', t, { hl: Object.fromEntries(used.map(i => [i, 'ok'])) }), A.vars({ sum: s }));
  const idx = 2, val = nums[idx] + 4, touched = add(idx + 1, val - nums[idx]); nums[idx] = val;
  A.step(`update(${idx}, ${val}): add +4 to slots ${touched.join(', ')} (add the lowest bit each time). Only these cover position ${idx + 1}.`, A.arr('nums (1-based)', [0, ...nums], { hl: { [idx + 1]: 'cur' } }), A.arr('tree', t, { hl: Object.fromEntries(touched.map(i => [i, 'cur'])) }));
  const [a, ua] = prefix(5), [b, ub] = prefix(1);
  A.step(`sumRange(1, 4) = prefix(5) − prefix(1) = (${ua.map(i => t[i]).join(' + ')}) − ${ub.map(i => t[i]).join(' + ')} = ${a - b}.`, A.arr('tree', t, { hl: Object.fromEntries([...ua.map(i => [i, 'ok']), ...ub.map(i => [i, 'bad'])]) }), A.text('Result', a - b, 'ok'));
}
A.scenario('Eight values', '[2,1,5,3,4,2,6,1]', () => run([2, 1, 5, 3, 4, 2, 6, 1]));
""",
        ),
    ],
)
