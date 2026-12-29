"""128. Longest Consecutive Sequence"""

PROBLEM = dict(
    num=128,
    slug='longest-consecutive-sequence',
    title='Longest Consecutive Sequence',
    diff='Medium',
    topic='Hashmap',
    spec=r"""
Given an unsorted integer array `nums`, return the length of the longest run of consecutive integers (e.g. 1, 2, 3, 4) that can be
formed from its values. Your algorithm must run in **O(n)** time.

**Example 1**
```
Input:  nums = [100,4,200,1,3,2]
Output: 4   (1, 2, 3, 4)
```

**Example 2**
```
Input:  nums = [0,3,7,2,5,8,4,6,0,1]
Output: 9
```

**Constraints**
* `0 <= nums.length <= 10^5`; `-10^9 <= nums[i] <= 10^9`
""",
    test=r"""
static LongestConsecutiveSequence solution;

TEST(example1) { expectEqual(4, solution.longestConsecutive({100, 4, 200, 1, 3, 2})); }

TEST(withDuplicates) { expectEqual(9, solution.longestConsecutive({0, 3, 7, 2, 5, 8, 4, 6, 0, 1})); }

TEST(empty) { expectEqual(0, solution.longestConsecutive({})); }
""",
    versions=[
        dict(
            name='Sort and scan',
            idea='After sorting, consecutive values sit next to each other.',
            approach=r"""
**Sort.** Sort, then scan: extend the run when `a[i] == a[i-1] + 1`, ignore duplicates, and reset otherwise.

* Time: **O(n log n)** — sorting.
* Space: **O(log n)** — the sort's recursion stack.
""",
            code=r"""
class LongestConsecutiveSequence {
public:
    int longestConsecutive(const std::vector<int>& nums) {
        if (std::ssize(nums) == 0) return 0;
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        int best = 1, run = 1;
        for (int i = 1; i < std::ssize(a); ++i) {
            if (a[i] == a[i - 1]) continue;
            run = (a[i] == a[i - 1] + 1) ? run + 1 : 1;
            best = std::max(best, run);
        }
        return best;
    }
};
""",
            tc='nlogn',
            sc='log',
            trace=r"""
function run(nums) {
  const a = nums.slice().sort((x, y) => x - y);
  let best = 1, len = 1;
  A.step('Sort the values.', A.arr('nums', nums), A.arr('sorted', a));
  for (let i = 1; i < a.length; i++) {
    if (a[i] === a[i - 1]) { A.step(`${a[i]} is a duplicate. Ignore it.`, A.arr('sorted', a, { hl: { [i]: 'dim' } }), A.vars({ run: len, best })); continue; }
    len = a[i] === a[i - 1] + 1 ? len + 1 : 1; best = Math.max(best, len);
    A.step(len > 1 ? `${a[i]} follows ${a[i - 1]}, so the run grows to ${len}.` : `${a[i]} does not follow ${a[i - 1]}, so a new run starts.`, A.arr('sorted', a, { hl: { [i]: len > 1 ? 'ok' : 'bad' } }), A.vars({ run: len, best }));
  }
  A.step(`Longest run: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Classic', 'nums = [100,4,200,1,3,2]', () => run([100, 4, 200, 1, 3, 2]));
""",
        ),
        dict(
            name='Hash set, count from run starts',
            idea='Put everything in a set; only start counting from numbers whose predecessor is missing.',
            approach=r"""
**Run starts only.** Put all values in a hash set (our own `MyHashSet`). A value `x` starts a run if `x - 1` is not in the set. Only from such starts,
count `x + 1, x + 2, …` while present. Each value is visited by at most one counting walk.

* Time: **O(n)** — every value is counted at most once across all runs.
* Space: **O(n)** — the set.
""",
            code=r"""
class LongestConsecutiveSequence {
public:
    int longestConsecutive(const std::vector<int>& nums) {
        MyHashSet<int> set;
        for (int x : nums) set.insert(x);
        int best = 0;
        for (int x : set) {
            if (!set.contains(x - 1)) {
                int len = 1;
                while (set.contains(x + len)) ++len;
                best = std::max(best, len);
            }
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  const set = new Set(a), vals = [...set];
  let best = 0;
  A.step('Put every value in a set. A value starts a run only if value − 1 is missing.', A.arr('nums', a), A.hashTable('set', set));
  for (const x of vals) {
    if (set.has(x - 1)) { A.step(`${x} is not a run start, because ${x - 1} is present. Skip it.`, A.arr('values', vals, { hl: { [vals.indexOf(x)]: 'dim' } }), A.vars({ best })); continue; }
    let len = 1; while (set.has(x + len)) len++;
    const run = [...Array(len).keys()].map(t => x + t);
    best = Math.max(best, len);
    A.step(`${x} starts a run: ${run.join(', ')}, length ${len}. Best is ${best}.`, A.arr('values', vals, { hl: vals.map((v, i) => [i, run.includes(v) ? (v === x ? 'cur' : 'ok') : '']) }), A.vars({ best }));
  }
  A.step(`The longest consecutive run has length ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Classic', 'nums = [100,4,200,1,3,2]', () => run([100, 4, 200, 1, 3, 2]));
A.scenario('Edge: duplicates', 'nums = [1,2,0,1]', () => run([1, 2, 0, 1]));
""",
        ),
    ],
)
