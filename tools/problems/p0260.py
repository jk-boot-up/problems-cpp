"""260. Single Number III"""

PROBLEM = dict(
    num=260,
    slug='single-number-iii',
    title='Single Number III',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
In `nums`, exactly two elements appear once and every other element appears exactly twice. Return the two single elements, in any order,
using O(1) extra space.

**Example**
```
[1,2,1,3,2,5] → [3,5]
[-1,0]        → [-1,0]
```

**Constraints**
* `2 <= nums.length <= 3 * 10^4`
""",
    test=r"""
static SingleNumberIII solution;

static std::vector<int> sorted(std::vector<int> a) {
    std::sort(a.begin(), a.end());
    return a;
}

TEST(examples) {
    expectEqual({3, 5}, sorted(solution.singleNumber({1, 2, 1, 3, 2, 5})));
    expectEqual({-1, 0}, sorted(solution.singleNumber({-1, 0})));
    expectEqual({0, 1}, sorted(solution.singleNumber({0, 1})));
    expectEqual({INT_MIN, 7}, sorted(solution.singleNumber({7, 4, INT_MIN, 4})));
}
""",
    versions=[
        dict(
            name='Set of open numbers',
            idea='Put a number into the set at the first time and remove it at the second.',
            approach=r"""
**Hash set.** All pairs disappear, so only the two single numbers are left.

* Time: **O(n)** — one set access per number.
* Space: **O(n)** — up to half of the numbers wait for their partner.
""",
            code=r"""
class SingleNumberIII {
public:
    std::vector<int> singleNumber(const std::vector<int>& nums) {
        MyHashSet<int> open;
        for (int x : nums)
            if (!open.insert(x)) open.erase(x);
        std::vector<int> out(2);
        int i = 0;
        for (int x : open) out[i++] = x;
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const S = new Set(); A.step('Every number waits for its partner.', A.arr('nums', a)); a.forEach((x, i) => { const h = S.has(x); if (h) S.delete(x); else S.add(x); A.step(h ? `${x} again: remove it.` : `${x}: put it into the set.`, A.arr('nums', a, { hl: { [i]: h ? 'bad' : 'cur' } }), A.hashTable('open', S, h ? {} : { hl: x })); }); A.step('Two numbers have no partner.', A.arr('Result', [...S]));
}
A.scenario('Six numbers', '[1,2,1,3,2,5]', () => run([1, 2, 1, 3, 2, 5]));
A.scenario('Negative number', '[7,4,-8,4]', () => run([7, 4, -8, 4]));
""",
        ),
        dict(
            name='XOR and split by a differing bit',
            idea='XOR of everything is a ^ b; any set bit of it splits the numbers into two groups, one holding each answer.',
            approach=r"""
**Two-group XOR.** XOR-ing everything cancels the pairs and leaves `x = a ^ b`, which is non-zero. Its lowest set bit `x & -x` is a bit
where `a` and `b` differ. XOR the numbers that have that bit into one value and the rest into another: pairs still cancel inside each
group, leaving `a` and `b`.

* Time: **O(n)** — two passes.
* Space: **O(1)**.
""",
            code=r"""
class SingleNumberIII {
public:
    std::vector<int> singleNumber(const std::vector<int>& nums) {
        int x = 0;
        for (int v : nums) x ^= v;
        int bit = x & -x;
        int a = 0, b = 0;
        for (int v : nums) {
            if ((v & bit) != 0) a ^= v;
            else b ^= v;
        }
        return {a, b};
    }
};
""",
            trace=r"""
function run(nums) {
  const bin = v => (v >>> 0).toString(2).padStart(4, '0').slice(-4);
  let x = 0; nums.forEach(v => (x ^= v));
  A.step('XOR every number. Pairs cancel, so what remains is a ^ b.', A.arr('nums', nums), A.vars({ 'a ^ b': x, bits: bin(x) }));
  const bit = x & -x;
  A.step(`The lowest set bit of ${x} is ${bit} (${bin(bit)}). a and b differ there, so it splits them apart.`, A.vars({ 'a ^ b': bin(x), bit: bin(bit) }));
  let a = 0, b = 0; const hl = {};
  nums.forEach((v, i) => { if (v & bit) { a ^= v; hl[i] = 'cur'; } else { b ^= v; hl[i] = 'alt'; } });
  A.step(`Group with the bit (orange): XOR = ${a}. Group without it (blue): XOR = ${b}. Pairs always land in the same group and cancel.`, A.arr('nums', nums, { hl }), A.vars({ groupWithBit: a, groupWithout: b }));
  A.step(`The two single numbers are ${a} and ${b}.`, A.text('Result', `[${a}, ${b}]`, 'ok'));
}
A.scenario('Classic', '[1,2,1,3,2,5]', () => run([1, 2, 1, 3, 2, 5]));
""",
        ),
    ],
)
