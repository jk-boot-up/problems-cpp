"""15. 3Sum"""

PROBLEM = dict(
    num=15,
    slug='3sum',
    title='3Sum',
    diff='Medium',
    topic='Two Pointers',
    spec=r"""
Return all **unique** triplets `[a, b, c]` from `nums` (at different indices) with `a + b + c == 0`. The answer must not
contain duplicate triplets; order does not matter.

**Example 1**
```
Input:  nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]
```

**Example 2**
```
Input:  nums = [0,1,1]
Output: []
```

**Example 3**
```
Input:  nums = [0,0,0]
Output: [[0,0,0]]
```

**Constraints**
* `3 <= nums.length <= 3000`
* `-10^5 <= nums[i] <= 10^5`
""",
    test=r"""
static ThreeSum solution;

TEST(example1) {
    expectEqual(std::set<std::vector<int>>{{-1, -1, 2}, {-1, 0, 1}}, asSet(solution.threeSum({-1, 0, 1, 2, -1, -4})));
}

TEST(none) { expectEqual({}, solution.threeSum({0, 1, 1})); }

TEST(zeros) { expectEqual({{0, 0, 0}}, solution.threeSum({0, 0, 0, 0})); }
""",
    versions=[
        dict(
            name='Hash set per fixed number',
            idea='Fix nums[i]; scan the rest with a hash set looking for the value that completes the triplet.',
            approach=r"""
**Hashing.** Sort (so triplets come out in a canonical order), then for each `i` scan `j > i` with a set of seen values:
if `-(nums[i] + nums[j])` was seen, record the triplet. A set of triplets removes duplicates.

* Time: **O(n²)** — n fixed values × a linear scan.
* Space: **O(n)** — the seen set (plus the output).
""",
            code=r"""
class ThreeSum {
public:
    std::vector<std::vector<int>> threeSum(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        std::sort(a.begin(), a.end());
        MyHashSet<std::vector<int>> found;
        for (int i = 0; i < std::ssize(a) - 2; ++i) {
            MyHashSet<int> seen;
            for (int j = i + 1; j < std::ssize(a); ++j) {
                int need = -a[i] - a[j];
                if (seen.contains(need)) {
                    found.insert({a[i], need, a[j]});
                }
                seen.insert(a[j]);
            }
        }
        return {found.begin(), found.end()};
    }
};
""",
            trace=r"""
function run(orig) {
  const a = orig.slice().sort((x, y) => x - y), found = new Set();
  A.step('Sort, then for each fixed value scan the rest with a set of values seen so far.', A.arr('sorted', a));
  for (let i = 0; i < a.length - 2; i++) {
    const seen = new Set();
    for (let j = i + 1; j < a.length; j++) {
      const need = -a[i] - a[j], hit = seen.has(need);
      if (hit) found.add(`[${a[i]},${need},${a[j]}]`);
      A.step(`Fixed ${a[i]}, current ${a[j]}: we need ${need}. ${hit ? 'It was seen, so record the triplet.' : 'Not seen yet.'}`, A.arr('sorted', a, { hl: { [i]: 'alt', [j]: hit ? 'ok' : 'cur' } }), A.hashTable('seen', seen), A.arr('triplets', [...found]));
      seen.add(a[j]);
    }
  }
  A.step(`The set removed duplicates. ${found.size} unique triplet${found.size === 1 ? '' : 's'}.`, A.arr('triplets', [...found], { hl: [...found].map((_, t) => [t, 'ok']) }));
}
A.scenario('Small input', 'nums = [-1,0,1,2,-1]', () => run([-1, 0, 1, 2, -1]));
""",
        ),
        dict(
            name='Sort + two pointers',
            idea='Sort, fix the first number, then find pairs summing to its negative with two pointers, skipping duplicates.',
            approach=r"""
**Sort + two pointers.** Sort the array. For each `i` (skipping a value equal to the previous one), search `i+1..n-1` with `l`
and `r` for pairs summing to `-nums[i]`. On a hit, record it and skip equal neighbours on both sides. Stop once
`nums[i] > 0`, because then all three numbers are positive.

* Time: **O(n²)** — n choices of i, each with a linear two-pointer scan (the sort is O(n log n)).
* Space: **O(1)** — apart from sorting and the output.
""",
            code=r"""
class ThreeSum {
public:
    std::vector<std::vector<int>> threeSum(std::vector<int> nums) {
        std::sort(nums.begin(), nums.end());
        std::vector<std::vector<int>> out;
        for (int i = 0; i < std::ssize(nums) - 2 && nums[i] <= 0; ++i) {
            if (i > 0 && nums[i] == nums[i - 1]) {
                continue;
            }
            int l = i + 1, r = std::ssize(nums) - 1;
            while (l < r) {
                int sum = nums[i] + nums[l] + nums[r];
                if (sum < 0) {
                    ++l;
                } else if (sum > 0) {
                    --r;
                } else {
                    out.push_back({nums[i], nums[l], nums[r]});
                    while (l < r && nums[l] == nums[l + 1]) ++l;
                    while (l < r && nums[r] == nums[r - 1]) --r;
                    ++l;
                    --r;
                }
            }
        }
        return out;
    }
};
""",
            trace=r"""
function run(orig) {
  const a = orig.slice().sort((x, y) => x - y), out = [];
  A.step('Sort first. Then fix one number and look for a pair that cancels it.', A.arr('input', orig), A.arr('sorted', a));
  for (let i = 0; i < a.length - 2 && a[i] <= 0; i++) {
    if (i > 0 && a[i] === a[i - 1]) { A.step(`${a[i]} equals the previous fixed value. Skip it to avoid duplicate triplets.`, A.arr('nums', a, { ptr: [[i, 'i']], hl: { [i]: 'dim' } })); continue; }
    let l = i + 1, r = a.length - 1;
    A.step(`Fix nums[${i}] = ${a[i]}. We need a pair summing to ${-a[i]}.`, A.arr('nums', a, { ptr: [[i, 'i'], [l, 'l'], [r, 'r']], hl: { [i]: 'alt' } }), A.arr('triplets', out.map(t => `[${t}]`)));
    while (l < r) {
      const s = a[i] + a[l] + a[r];
      const base = { [i]: 'alt', [l]: 'cur', [r]: 'cur' };
      if (s < 0) { A.step(`${a[i]} + ${a[l]} + ${a[r]} = ${s} is below 0. Move l right.`, A.arr('nums', a, { ptr: [[i, 'i'], [l, 'l'], [r, 'r']], hl: base })); l++; }
      else if (s > 0) { A.step(`${a[i]} + ${a[l]} + ${a[r]} = ${s} is above 0. Move r left.`, A.arr('nums', a, { ptr: [[i, 'i'], [l, 'l'], [r, 'r']], hl: base })); r--; }
      else {
        out.push([a[i], a[l], a[r]]);
        A.step(`${a[i]} + ${a[l]} + ${a[r]} = 0. Record [${a[i]}, ${a[l]}, ${a[r]}], skip any equal neighbours, then move both pointers.`, A.arr('nums', a, { ptr: [[i, 'i'], [l, 'l'], [r, 'r']], hl: { [i]: 'ok', [l]: 'ok', [r]: 'ok' } }), A.arr('triplets', out.map(t => `[${t}]`), { hl: { [out.length - 1]: 'ok' } }));
        while (l < r && a[l] === a[l + 1]) l++;
        while (l < r && a[r] === a[r - 1]) r--;
        l++; r--;
      }
    }
  }
  A.step(`Found ${out.length} unique triplet${out.length === 1 ? '' : 's'}.`, A.arr('triplets', out.map(t => `[${t}]`), { hl: out.map((_, t) => [t, 'ok']) }), A.text('Result', JSON.stringify(out), 'ok'));
}
A.scenario('Duplicates in input', 'nums = [-1,0,1,2,-1,-4]', () => run([-1, 0, 1, 2, -1, -4]));
A.scenario('Edge: all zeros', 'nums = [0,0,0,0]', () => run([0, 0, 0, 0]));
""",
        ),
    ],
)
