"""454. 4Sum II"""

PROBLEM = dict(
    num=454,
    slug='4sum-ii',
    title='4Sum II',
    diff='Medium',
    topic='Hash Map',
    spec=r"""
Given four arrays of length `n`, count tuples `(i, j, k, l)` with `nums1[i] + nums2[j] + nums3[k] + nums4[l] == 0`.

**Example**
```
nums1 = [1,2], nums2 = [-2,-1], nums3 = [-1,2], nums4 = [0,2] → 2
nums1 = [0], nums2 = [0], nums3 = [0], nums4 = [0] → 1
```

**Constraints**
* `1 <= n <= 200`, `-2^28 <= values <= 2^28`
""",
    test=r"""
static FourSumII solution;

TEST(examples) {
    expectEqual(2, solution.fourSumCount({1, 2}, {-2, -1}, {-1, 2}, {0, 2}));
    expectEqual(1, solution.fourSumCount({0}, {0}, {0}, {0}));
    expectEqual(16, solution.fourSumCount({0, 0}, {0, 0}, {0, 0}, {0, 0}));
    expectEqual(0, solution.fourSumCount({1}, {1}, {1}, {1}));
}
""",
    versions=[
        dict(
            name='Try every tuple',
            idea='Four nested loops over all n⁴ tuples.',
            approach=r"""
**Brute force.** Check every `(i, j, k, l)`.

* Time: **O(n⁴)** — four nested loops.
* Space: **O(1)**.
""",
            code=r"""
class FourSumII {
public:
    int fourSumCount(const std::vector<int>& nums1, const std::vector<int>& nums2, const std::vector<int>& nums3,
                     const std::vector<int>& nums4) {
        int count = 0;
        for (int a : nums1)
            for (int b : nums2)
                for (int c : nums3)
                    for (int d : nums4)
                        if (a + b + c + d == 0) ++count;
        return count;
    }
};
""",
            tc='exp',
            sc='1',
            trace=r"""
function run(A1, A2, A3, A4) {
  let count = 0;
  A.step(`Try all ${A1.length * A2.length * A3.length * A4.length} tuples.`, A.arr('nums1', A1), A.arr('nums2', A2), A.arr('nums3', A3), A.arr('nums4', A4));
  A1.forEach(a => A2.forEach(b => A3.forEach(c => A4.forEach(d => { const s = a + b + c + d; if (s === 0) count++; A.step(`${a} + ${b} + ${c} + ${d} = ${s}${s === 0 ? ': count it' : ''}.`, A.vars({ count })); }))));
  A.step(`${count} zero-sum tuples.`, A.text('Result', count, 'ok'));
}
A.scenario('Example', '[1,2] [-2,-1] [-1,2] [0,2]', () => run([1, 2], [-2, -1], [-1, 2], [0, 2]));
""",
        ),
        dict(
            name='Pair sums in a hash map',
            idea='Meet in the middle: count every a + b, then look up −(c + d).',
            approach=r"""
**Split in halves.** Store how often each sum `a + b` occurs (from the first two arrays) in a `MyHashMap`. For each `c + d` from the other
two, add the count of `-(c + d)`.

* Time: **O(n²)** — two double loops.
* Space: **O(n²)** — up to `n²` distinct sums.
""",
            code=r"""
class FourSumII {
public:
    int fourSumCount(const std::vector<int>& nums1, const std::vector<int>& nums2, const std::vector<int>& nums3,
                     const std::vector<int>& nums4) {
        MyHashMap<int, int> pairs;
        for (int a : nums1)
            for (int b : nums2) ++pairs[a + b];
        int count = 0;
        for (int c : nums3)
            for (int d : nums4) count += pairs.getOrDefault(-(c + d), 0);
        return count;
    }
};
""",
            trace=r"""
function run(A1, A2, A3, A4) {
  const m = new Map();
  A.step('Count every sum a + b from the first two arrays.', A.arr('nums1', A1), A.arr('nums2', A2));
  A1.forEach(a => A2.forEach(b => m.set(a + b, (m.get(a + b) || 0) + 1)));
  A.step(`${m.size} distinct pair sums.`, A.hashTable('a + b → count', m));
  let count = 0;
  A3.forEach(c => A4.forEach(d => { const need = -(c + d), got = m.get(need) || 0; count += got; A.step(`c + d = ${c} + ${d} = ${c + d}; need a + b = ${need}: ${got} way${got === 1 ? '' : 's'}.`, A.hashTable('a + b → count', m, { hl: need }), A.vars({ count })); }));
  A.step(`${count} zero-sum tuples.`, A.text('Result', count, 'ok'));
}
A.scenario('Example', '[1,2] [-2,-1] [-1,2] [0,2]', () => run([1, 2], [-2, -1], [-1, 2], [0, 2]));
""",
        ),
    ],
)
