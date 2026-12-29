"""136. Single Number"""

PROBLEM = dict(
    num=136,
    slug='single-number',
    title='Single Number',
    diff='Easy',
    topic='Bit Manipulation',
    spec=r"""
Every element of a non-empty array appears **twice** except one. Find that one, in linear time and constant extra space.

**Example**
```
[2,2,1] → 1,   [4,1,2,1,2] → 4,   [1] → 1
```

**Constraints**
* `1 <= nums.length <= 3 * 10^4`
""",
    test=r"""
static SingleNumber solution;

TEST(examples) {
    expectEqual(1, solution.singleNumber({2, 2, 1}));
    expectEqual(4, solution.singleNumber({4, 1, 2, 1, 2}));
    expectEqual(1, solution.singleNumber({1}));
}

TEST(negatives) { expectEqual(-5, solution.singleNumber({-1, -5, -1})); }
""",
    versions=[
        dict(
            name='Hash set toggling',
            idea='Add a value when first seen and remove it when seen again; one value remains.',
            approach=r"""
**`MyHashSet`.** `add` returns false for the second copy, so remove it then. The set ends with the single value.

* Time: **O(n)** — one pass of O(1) average set operations.
* Space: **O(n)** — up to n/2 values in the set.
""",
            code=r"""
class SingleNumber {
public:
    int singleNumber(const std::vector<int>& nums) {
        MyHashSet<int> seen;
        for (int v : nums) {
            if (!seen.insert(v)) seen.erase(v);
        }
        return *seen.begin();
    }
};
""",
            trace=r"""
function run(a) {
  const s = new Set();
  a.forEach((v, i) => { const had = s.has(v); if (had) s.delete(v); else s.add(v); A.step(had ? `${v} seen again: remove it.` : `${v} seen for the first time: add it.`, A.arr('nums', a, { hl: { [i]: had ? 'bad' : 'cur' } }), A.hashTable('set', s)); });
  A.step(`One value remains: ${[...s][0]}. This used O(n) extra space.`, A.text('Result', [...s][0], 'ok'));
}
A.scenario('Five values', 'nums = [4,1,2,1,2]', () => run([4, 1, 2, 1, 2]));
""",
        ),
        dict(
            name='XOR everything',
            idea='x ^ x = 0 and x ^ 0 = x, so XOR-ing everything cancels the pairs and leaves the single value.',
            approach=r"""
**XOR.** XOR is commutative and associative, `x ^ x = 0` and `x ^ 0 = x`; XOR all values and the pairs vanish.

* Time: **O(n)** — one pass.
* Space: **O(1)** — one accumulator.
""",
            code=r"""
class SingleNumber {
public:
    int singleNumber(const std::vector<int>& nums) {
        int x = 0;
        for (int v : nums) x ^= v;
        return x;
    }
};
""",
            trace=r"""
function run(a) {
  let x = 0;
  const bits = v => (v >>> 0).toString(2).padStart(4, '0').slice(-4).split('');
  A.step('XOR every value into an accumulator. Equal pairs cancel to 0.', A.arr('nums', a), A.arr('acc (bits)', bits(x), { noIdx: true }));
  a.forEach((v, i) => { const before = x; x ^= v; A.step(`${before} XOR ${v} = ${x}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr(`${v} (bits)`, bits(v), { noIdx: true }), A.arr('acc (bits)', bits(x), { noIdx: true, hl: Object.fromEntries(bits(x).map((c, t) => [t, c === '1' ? 'sel' : ''])) })); });
  A.step(`Every pair cancelled. ${x} is left over.`, A.text('Result', x, 'ok'));
}
A.scenario('Five values', 'nums = [4,1,2,1,2]', () => run([4, 1, 2, 1, 2]));
""",
        ),
    ],
)
