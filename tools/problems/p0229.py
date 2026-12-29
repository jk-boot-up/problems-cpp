"""229. Majority Element II"""

PROBLEM = dict(
    num=229,
    slug='majority-element-ii',
    title='Majority Element II',
    diff='Medium',
    topic='Arrays & Hashing',
    spec=r"""
Return all values that appear **more than ⌊n/3⌋ times** in `nums`, in any order.

**Example**
```
[3,2,3] → [3],   [1] → [1],   [1,2] → [1,2]
```

**Constraints**
* `1 <= nums.length <= 5 * 10^4`

**Follow-up:** O(n) time and O(1) space.
""",
    test=r"""
static MajorityElementII solution;

TEST(examples) {
    expectEqual({3}, solution.majorityElement({3, 2, 3}));
    expectEqual({1}, solution.majorityElement({1}));
    expectEqual(std::set<int>{1, 2}, asSet(solution.majorityElement({1, 2})));
}

TEST(zeros) { expectEqual({0}, solution.majorityElement({0, 0, 0})); }
""",
    versions=[
        dict(
            name='Count all numbers',
            idea='A map of counters shows which numbers occur more than n / 3 times.',
            approach=r"""
**Hash map.** At most two numbers can occur that often. When a counter passes the limit for the first time, add the number to the result.

* Time: **O(n)** — one map access per number.
* Space: **O(n)** — the counters.
""",
            code=r"""
class MajorityElementII {
public:
    std::vector<int> majorityElement(const std::vector<int>& nums) {
        MyHashMap<int, int> count;
        std::vector<int> out;
        for (int x : nums)
            if ((++count[x]) == std::ssize(nums) / 3 + 1) out.push_back(x);
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const C = new Map(), O = [], k = Math.floor(a.length / 3); A.step(`More than ${a.length} / 3 means at least ${k + 1} times.`, A.arr('nums', a)); a.forEach((x, i) => { C.set(x, (C.get(x) || 0) + 1); const o = C.get(x) === k + 1; if (o) O.push(x); A.step(`${x}: ${C.get(x)}${o ? ', enough' : ''}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'cur' } }), A.hashTable('count', C, { hl: x }), A.arr('result', O, { noIdx: true })); }); A.step(`${O.length} number${O.length === 1 ? '' : 's'}.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two numbers', '[1,1,1,3,3,2,2,2]', () => run([1, 1, 1, 3, 3, 2, 2, 2]));
A.scenario('One number', '[3,2,3]', () => run([3, 2, 3]));
""",
        ),
        dict(
            name='Two-candidate voting',
            idea='At most two values can exceed n/3; extended Boyer–Moore keeps two candidates, then a second pass verifies them.',
            approach=r"""
**Boyer–Moore with two slots.** A matching value adds a vote to its slot; an empty slot adopts the value; otherwise both slots lose a vote
(three distinct values cancel). Survivors are only candidates, so count them in a second pass.

* Time: **O(n)** — two passes.
* Space: **O(1)** — two candidates and two counters.
""",
            code=r"""
class MajorityElementII {
public:
    std::vector<int> majorityElement(const std::vector<int>& nums) {
        int c1 = 0, c2 = 1, n1 = 0, n2 = 0;
        for (int x : nums) {
            if (x == c1) ++n1;
            else if (x == c2) ++n2;
            else if (n1 == 0) {
                c1 = x;
                n1 = 1;
            } else if (n2 == 0) {
                c2 = x;
                n2 = 1;
            } else {
                --n1;
                --n2;
            }
        }
        n1 = 0;
        n2 = 0;
        for (int x : nums) {
            if (x == c1) ++n1;
            else if (x == c2) ++n2;
        }
        std::vector<int> out;
        if (n1 > std::ssize(nums) / 3) out.push_back(c1);
        if (n2 > std::ssize(nums) / 3) out.push_back(c2);
        return out;
    }
};
""",
            trace=r"""
function run(a) {
  let c1 = null, c2 = null, n1 = 0, n2 = 0;
  A.step('Keep two candidates. Three different values cancel each other out, so a value above n/3 must survive.', A.arr('nums', a), A.vars({ c1: '-', n1, c2: '-', n2 }));
  a.forEach((x, i) => {
    let msg;
    if (x === c1) { n1++; msg = `${x} votes for candidate 1.`; }
    else if (x === c2) { n2++; msg = `${x} votes for candidate 2.`; }
    else if (!n1) { c1 = x; n1 = 1; msg = `Slot 1 is empty: ${x} becomes candidate 1.`; }
    else if (!n2) { c2 = x; n2 = 1; msg = `Slot 2 is empty: ${x} becomes candidate 2.`; }
    else { n1--; n2--; msg = `${x} matches neither: all three cancel, so both counts drop.`; }
    A.step(msg, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.vars({ c1: c1 ?? '-', n1, c2: c2 ?? '-', n2 }));
  });
  const res = [c1, c2].filter((c, k) => c !== null && (k === 0 || c !== c1) && a.filter(x => x === c).length > Math.floor(a.length / 3));
  A.step(`Second pass: count the candidates. Those above ${Math.floor(a.length / 3)}: [${res}].`, A.arr('nums', a, { hl: Object.fromEntries(a.map((x, i) => [i, res.includes(x) ? 'ok' : 'dim'])) }), A.text('Result', JSON.stringify(res), 'ok'));
}
A.scenario('Two winners', 'nums = [1,1,1,3,3,2,2,2]', () => run([1, 1, 1, 3, 3, 2, 2, 2]));
""",
        ),
    ],
)
