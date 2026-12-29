"""3005. Count Elements With Maximum Frequency"""

PROBLEM = dict(
    num=3005,
    slug='count-elements-with-maximum-frequency',
    title='Count Elements With Maximum Frequency',
    diff='Easy',
    topic='Counting',
    spec=r"""
Return the sum of the frequencies of all values that have the highest frequency in `nums`.

**Example**
```
[1,2,2,3,1,4] → 4   (1 and 2 occur twice each)
[1,2,3,4,5]   → 5
```

**Constraints**
* `1 <= nums.length <= 100`, `1 <= nums[i] <= 100`
""",
    test=r"""
static MaxFrequencyElements solution;

TEST(examples) {
    expectEqual(4, solution.maxFrequencyElements({1, 2, 2, 3, 1, 4}));
    expectEqual(5, solution.maxFrequencyElements({1, 2, 3, 4, 5}));
    expectEqual(3, solution.maxFrequencyElements({7, 7, 7, 1}));
}
""",
    versions=[
        dict(
            name='Count first, then add',
            idea='Build the counts, find the largest, and add up all equal ones.',
            approach=r"""
**Two passes.** The hash map holds the counts. A pass over the counts finds the maximum, another one adds the counts that equal it.

* Time: **O(n)** — counting and two passes.
* Space: **O(n)** — the map.
""",
            code=r"""
class MaxFrequencyElements {
public:
    int maxFrequencyElements(const std::vector<int>& nums) {
        MyHashMap<int, int> count;
        for (int x : nums) ++count[x];
        int most = 0, total = 0;
        for (int c : count.values()) most = std::max(most, c);
        for (int c : count.values())
            if (c == most) total += c;
        return total;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const c = new Map(); A.step('Count all values.', A.arr('nums', a)); a.forEach(x => c.set(x, (c.get(x) || 0) + 1)); A.step('The counts.', A.hashTable('count', c)); const m = Math.max(...c.values()); A.step(`The highest is ${m}.`, A.hashTable('count', c), A.vars({ highest: m })); let t = 0; c.forEach((v, k) => { if (v === m) { t += v; A.step(`${k} has this frequency: add ${v}.`, A.hashTable('count', c, { hl: k }), A.vars({ total: t })); } }); A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Two values tie', '[1,2,2,3,1,4]', () => run([1, 2, 2, 3, 1, 4]));
""",
        ),
        dict(
            name='Update the total while counting',
            idea='When a count reaches a new maximum, restart the total; when it ties, add it.',
            approach=r"""
**One pass.** Count in an array. A count larger than `most` starts a new total; a count equal to `most` adds one more value of this frequency.

* Time: **O(n)** — one pass.
* Space: **O(1)** — 101 counters.
""",
            code=r"""
class MaxFrequencyElements {
public:
    int maxFrequencyElements(const std::vector<int>& nums) {
        std::vector<int> count(101);
        int most = 0, total = 0;
        for (int x : nums) {
            int c = ++count[x];
            if (c > most) {
                most = c;
                total = c;
            } else if (c == most) total += c;
        }
        return total;
    }
};
""",
            trace=r"""
function run(a) {
  const c = {}; let m = 0, t = 0; A.step('Count and keep the total for the highest frequency.', A.arr('nums', a)); a.forEach((x, i) => { c[x] = (c[x] || 0) + 1; let s; if (c[x] > m) { m = t = c[x]; s = 'a new highest frequency, restart the total'; } else if (c[x] === m) { t += m; s = 'ties the highest, add it'; } else s = 'below the highest'; A.step(`${x} has the count ${c[x]}: ${s}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.map('count', c, { hl: String(x) }), A.vars({ highest: m, total: t })); }); A.step(`Total: ${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Two values tie', '[1,2,2,3,1,4]', () => run([1, 2, 2, 3, 1, 4]));
A.scenario('One value leads', '[7,7,1,7]', () => run([7, 7, 1, 7]));
""",
        ),
    ],
)
