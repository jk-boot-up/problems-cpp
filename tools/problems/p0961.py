"""961. N-Repeated Element in Size 2N Array"""

PROBLEM = dict(
    num=961,
    slug='n-repeated-element-in-size-2n-array',
    title='N-Repeated Element in Size 2N Array',
    diff='Easy',
    topic='Arrays & Hashing',
    spec=r"""
`nums` has `2n` elements and `n + 1` different values; one value occurs `n` times. Return it.

**Example**
```
[1,2,3,3]         → 3
[2,1,2,5,3,2]     → 2
[5,1,5,2,5,3,5,4] → 5
```

**Constraints**
* `2 <= n <= 5000`
""",
    test=r"""
static RepeatedNTimes solution;

TEST(examples) {
    expectEqual(3, solution.repeatedNTimes({1, 2, 3, 3}));
    expectEqual(2, solution.repeatedNTimes({2, 1, 2, 5, 3, 2}));
    expectEqual(5, solution.repeatedNTimes({5, 1, 5, 2, 5, 3, 5, 4}));
    expectEqual(9, solution.repeatedNTimes({9, 5, 6, 9}));
}
""",
    versions=[
        dict(
            name='Hash set',
            idea='The first value seen twice is the answer.',
            approach=r"""
**Remember values.** All other values occur once, so any repetition is enough.

* Time: **O(n)** — expected.
* Space: **O(n)** — the set.
""",
            code=r"""
class RepeatedNTimes {
public:
    int repeatedNTimes(const std::vector<int>& nums) {
        MyHashSet<int> seen;
        for (int x : nums) {
            if (seen.contains(x)) return x;
            seen.insert(x);
        }
        return -1;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const s = new Set(); A.step('Remember every value.', A.arr('nums', a)); for (let i = 0; i < a.length; i++) { const f = s.has(a[i]); A.step(f ? `${a[i]} is already in the set.` : `${a[i]} is new.`, A.arr('nums', a, { hl: { [i]: f ? 'ok' : 'cur' } }), A.hashTable('seen', s.add(a[i]), { hl: a[i] })); if (f) { A.step(`Element ${a[i]}.`, A.text('Result', a[i], 'ok')); return; } }
}
A.scenario('Far apart', '[9,5,6,9]', () => run([9, 5, 6, 9]));
""",
        ),
        dict(
            name='Two equal elements within four places',
            idea='The element fills half of the array, so two copies must be close together.',
            approach=r"""
**Pigeonhole.** If all copies were at least four places apart, `n` copies would need `4(n - 1) + 1` places, which is more than `2n` for `n >= 2`. So somewhere two copies have a distance of at most three; all other values occur only once. Compare each element with the three before it.

* Time: **O(n)** — three comparisons per element.
* Space: **O(1)**
""",
            code=r"""
class RepeatedNTimes {
public:
    int repeatedNTimes(const std::vector<int>& nums) {
        for (int i = 1;; ++i)
            for (int j = std::max(0, i - 3); j < i; ++j)
                if (nums[i] == nums[j]) return nums[i];
    }
};
""",
            trace=r"""
function run(a) {
  A.step('Compare every element with the three before it.', A.arr('nums', a), A.vars({ n: a.length / 2 })); for (let i = 1; ; i++) { const f = Math.max(0, i - 3); let j = f; while (j < i && a[j] !== a[i]) j++; const o = j < i; A.step(o ? `${a[i]} was already at index ${j}.` : `${a[i]} differs from ${a.slice(f, i).join(', ')}.`, A.arr('nums', a, { range: [f, i], hl: { ...Object.fromEntries([...Array(i - f).keys()].map(k => [f + k, 'sel'])), ...(o ? { [j]: 'ok' } : {}), [i]: o ? 'ok' : 'cur' } })); if (o) { A.step('Only the wanted element occurs more than once.', A.arr('nums', a, { hl: Object.fromEntries(a.map((x, k) => [k, x === a[i] ? 'ok' : ''])) })); A.step(`Element ${a[i]}.`, A.text('Result', a[i], 'ok')); return; } }
}
A.scenario('Far apart', '[9,5,6,9]', () => run([9, 5, 6, 9]));
A.scenario('Later in the array', '[1,4,2,6,3,7,3,3]', () => run([1, 4, 2, 6, 3, 7, 3, 3]));
""",
        ),
    ],
)
