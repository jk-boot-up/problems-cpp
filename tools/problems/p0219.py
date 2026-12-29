"""219. Contains Duplicate II"""

PROBLEM = dict(
    num=219,
    slug='contains-duplicate-ii',
    title='Contains Duplicate II',
    diff='Easy',
    topic='Hashmap',
    spec=r"""
Return `true` if there are two **distinct** indices `i` and `j` with `nums[i] == nums[j]` and `|i - j| <= k`.

**Example 1**
```
Input:  nums = [1,2,3,1], k = 3
Output: true
```

**Example 2**
```
Input:  nums = [1,0,1,1], k = 1
Output: true
```

**Example 3**
```
Input:  nums = [1,2,3,1,2,3], k = 2
Output: false
```

**Constraints**
* `1 <= nums.length <= 10^5`; `0 <= k <= 10^5`
""",
    test=r"""
static ContainsDuplicateII solution;

TEST(farApartButWithinK) { expectTrue(solution.containsNearbyDuplicate({1, 2, 3, 1}, 3)); }

TEST(adjacent) { expectTrue(solution.containsNearbyDuplicate({1, 0, 1, 1}, 1)); }

TEST(tooFar) { expectFalse(solution.containsNearbyDuplicate({1, 2, 3, 1, 2, 3}, 2)); }
""",
    versions=[
        dict(
            name='Check the next k values',
            idea='For each index, compare with the following k values.',
            approach=r"""
**Bounded brute force.** For every `i`, compare `nums[i]` with `nums[i+1..i+k]`.

* Time: **O(n·k)** — up to k comparisons per index.
* Space: **O(1)** — no extra structures.
""",
            code=r"""
class ContainsDuplicateII {
public:
    bool containsNearbyDuplicate(const std::vector<int>& nums, int k) {
        for (int i = 0; i < std::ssize(nums); ++i) {
            for (int j = i + 1; j <= i + k && j < std::ssize(nums); ++j) {
                if (nums[i] == nums[j]) return true;
            }
        }
        return false;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, k) {
  for (let i = 0; i < a.length; i++) {
    const hi = Math.min(a.length - 1, i + k);
    for (let j = i + 1; j <= hi; j++) if (a[i] === a[j]) { A.step(`nums[${i}] equals nums[${j}], within ${k}. The answer is true.`, A.arr('nums', a, { range: [i, hi], hl: { [i]: 'ok', [j]: 'ok' } }), A.text('Result', 'true', 'ok')); return; }
    A.step(`Compare ${a[i]} with the next ${hi - i} value${hi - i === 1 ? '' : 's'}: no match.`, A.arr('nums', a, { range: [i, hi], hl: { [i]: 'cur' } }));
  }
  A.step('No match found. Each index did up to k comparisons.', A.text('Result', 'false', 'bad'));
}
A.scenario('Duplicates too far apart', 'nums = [1,2,3,1,2,3], k = 2', () => run([1, 2, 3, 1, 2, 3], 2));
""",
        ),
        dict(
            name='Last-index map',
            idea='Remember the last index of every value; a repeat within k positions answers true.',
            approach=r"""
**Last occurrence.** Map each value to the last index where it appeared. At index `i`, if `nums[i]` was seen at `j` with
`i - j <= k`, return `true`; then update the map.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the map of distinct values.
""",
            code=r"""
class ContainsDuplicateII {
public:
    bool containsNearbyDuplicate(const std::vector<int>& nums, int k) {
        MyHashMap<int, int> last;
        for (int i = 0; i < std::ssize(nums); ++i) {
            std::optional<int> j = last.get(nums[i]);
            if (j.has_value() && i - *j <= k) {
                return true;
            }
            last[nums[i]] = i;
        }
        return false;
    }
};
""",
            trace=r"""
function run(a, k) {
  const last = new Map();
  A.step(`Look for equal values at most ${k} positions apart. Remember the last index of each value.`, A.arr('nums', a), A.hashTable('last index', last));
  for (let i = 0; i < a.length; i++) {
    if (last.has(a[i])) {
      const j = last.get(a[i]), ok = i - j <= k;
      if (ok) { A.step(`${a[i]} was last at index ${j}, which is ${i - j} away, within ${k}. The answer is true.`, A.arr('nums', a, { range: [j, i], hl: { [j]: 'ok', [i]: 'ok' } }), A.text('Result', 'true', 'ok')); return; }
      A.step(`${a[i]} was last at index ${j}, which is ${i - j} away. That is too far, so update its last index to ${i}.`, A.arr('nums', a, { range: [j, i], hl: { [j]: 'bad', [i]: 'cur' } }), A.hashTable('last index', last));
    } else A.step(`${a[i]} is new. Remember it at index ${i}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.hashTable('last index', last));
    last.set(a[i], i);
  }
  A.step('No close duplicate exists, so the answer is false.', A.hashTable('last index', last), A.text('Result', 'false', 'bad'));
}
A.scenario('Close duplicate', 'nums = [1,2,3,1], k = 3', () => run([1, 2, 3, 1], 3));
A.scenario('Duplicates too far apart', 'nums = [1,2,3,1,2,3], k = 2', () => run([1, 2, 3, 1, 2, 3], 2));
""",
        ),
    ],
)
