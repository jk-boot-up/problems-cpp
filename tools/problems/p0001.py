"""1. Two Sum"""

PROBLEM = dict(
    num=1,
    slug='two-sum',
    title='Two Sum',
    diff='Easy',
    topic='Hashmap',
    spec=r"""
Given an integer array `nums` and an integer `target`, return the indices of the two numbers that add up to `target`.
Exactly one solution exists, and you may not use the same element twice. Return the indices in any order.

**Example 1**
```
Input:  nums = [2,7,11,15], target = 9
Output: [0,1]
```

**Example 2**
```
Input:  nums = [3,2,4], target = 6
Output: [1,2]
```

**Example 3**
```
Input:  nums = [3,3], target = 6
Output: [0,1]
```

**Constraints**
* `2 <= nums.length <= 10^4`; `-10^9 <= nums[i], target <= 10^9`

**Follow-up:** better than O(n²)?
""",
    test=r"""
static TwoSum solution;

TEST(example1) { expectEqual({0, 1}, solution.twoSum({2, 7, 11, 15}, 9)); }

TEST(example2) { expectEqual({1, 2}, solution.twoSum({3, 2, 4}, 6)); }

TEST(duplicates) { expectEqual({0, 1}, solution.twoSum({3, 3}, 6)); }
""",
    versions=[
        dict(
            name='Brute force',
            idea='Check every pair of indices.',
            approach=r"""
**All pairs.** Try every `i < j` until `nums[i] + nums[j] == target`.

* Time: **O(n²)** — about n²/2 pairs.
* Space: **O(1)** — no extra structures.
""",
            code=r"""
class TwoSum {
public:
    std::vector<int> twoSum(const std::vector<int>& nums, int target) {
        for (int i = 0; i < std::ssize(nums); ++i) {
            for (int j = i + 1; j < std::ssize(nums); ++j) {
                if (nums[i] + nums[j] == target) {
                    return {i, j};
                }
            }
        }
        throw std::invalid_argument("No solution");
    }
};
""",
            trace=r"""
function run(a, target) {
  let checks = 0;
  for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) {
    checks++;
    const hit = a[i] + a[j] === target;
    A.step(`${a[i]} + ${a[j]} = ${a[i] + a[j]}${hit ? ` = ${target}. Found it.` : '.'}`, A.arr('nums', a, { ptr: [[i, 'i'], [j, 'j']], hl: { [i]: hit ? 'ok' : 'cur', [j]: hit ? 'ok' : 'cur' } }), A.vars({ target, pairsChecked: checks }));
    if (hit) { A.step(`Answer [${i}, ${j}] after ${checks} checks. The worst case checks every pair.`, A.text('Result', `[${i}, ${j}]`, 'ok')); return; }
  }
}
A.scenario('Partner appears late', 'nums = [1,5,3,8,4], target = 12', () => run([1, 5, 3, 8, 4], 12));
""",
        ),
        dict(
            name='One-pass hash map',
            idea='As you scan, look up target − x among the values already seen; a hash map makes that lookup O(1).',
            approach=r"""
**Hash map of seen values.** For each `nums[i]`, check whether `target - nums[i]` was seen earlier; if so, return both indices.
Otherwise store `nums[i] → i`.

* Time: **O(n)** — one pass with O(1) average lookups.
* Space: **O(n)** — the map.
""",
            code=r"""
class TwoSum {
public:
    std::vector<int> twoSum(const std::vector<int>& nums, int target) {
        MyHashMap<int, int> seen;
        for (int i = 0; i < std::ssize(nums); ++i) {
            std::optional<int> j = seen.get(target - nums[i]);
            if (j.has_value()) {
                return {*j, i};
            }
            seen[nums[i]] = i;
        }
        throw std::invalid_argument("No solution");
    }
};
""",
            trace=r"""
function run(a, target) {
  const seen = new Map();
  A.step(`For each value, the partner we need is ${target} minus it. Check whether we have already seen that partner.`, A.arr('nums', a), A.hashTable('seen (value → index)', seen));
  for (let i = 0; i < a.length; i++) {
    const need = target - a[i];
    if (seen.has(need)) { A.step(`We need ${need}, and it was seen at index ${seen.get(need)}. Answer: [${seen.get(need)}, ${i}].`, A.arr('nums', a, { hl: { [seen.get(need)]: 'ok', [i]: 'ok' } }), A.hashTable('seen (value → index)', seen, { hl: need }), A.text('Result', `[${seen.get(need)}, ${i}]`, 'ok')); return; }
    seen.set(a[i], i);
    A.step(`${a[i]} needs ${need}, which we have not seen yet. Remember ${a[i]} at index ${i}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.hashTable('seen (value → index)', seen, { hl: a[i] }), A.vars({ target, need }));
  }
}
A.scenario('Partner appears later', 'nums = [3,2,4], target = 6', () => run([3, 2, 4], 6));
A.scenario('Classic', 'nums = [2,7,11,15], target = 9', () => run([2, 7, 11, 15], 9));
A.scenario('Edge: equal values', 'nums = [3,3], target = 6', () => run([3, 3], 6));
""",
        ),
    ],
)
