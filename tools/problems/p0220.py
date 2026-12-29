"""220. Contains Duplicate III"""

PROBLEM = dict(
    num=220,
    slug='contains-duplicate-iii',
    title='Contains Duplicate III',
    diff='Hard',
    topic='Sliding Window',
    spec=r"""
Given `nums`, `indexDiff` and `valueDiff`, return `true` if there are two indices `i != j` with `|i - j| <= indexDiff` and
`|nums[i] - nums[j]| <= valueDiff`.

**Example**
```
nums = [1,2,3,1],     indexDiff = 3, valueDiff = 0 → true
nums = [1,5,9,1,5,9], indexDiff = 2, valueDiff = 3 → false
```

**Constraints**
* `2 <= nums.length <= 10^5`, `-10^9 <= nums[i] <= 10^9`, `1 <= indexDiff <= nums.length`, `0 <= valueDiff <= 10^9`
""",
    test=r"""
static ContainsDuplicateIII solution;

TEST(examples) {
    expectTrue(solution.containsNearbyAlmostDuplicate({1, 2, 3, 1}, 3, 0));
    expectFalse(solution.containsNearbyAlmostDuplicate({1, 5, 9, 1, 5, 9}, 2, 3));
    expectTrue(solution.containsNearbyAlmostDuplicate({1, 0, 1, 1}, 1, 2));
}

TEST(negativesAndExtremes) {
    expectFalse(solution.containsNearbyAlmostDuplicate({-3, 3}, 2, 4));
    expectTrue(solution.containsNearbyAlmostDuplicate({-3, 3}, 2, 6));
    expectFalse(solution.containsNearbyAlmostDuplicate({INT_MIN, INT_MAX}, 1, INT_MAX));
    expectTrue(solution.containsNearbyAlmostDuplicate({-1, -1}, 1, 0));
}

TEST(windowLimit) {
    expectFalse(solution.containsNearbyAlmostDuplicate({1, 2, 3, 1}, 2, 0));
    expectTrue(solution.containsNearbyAlmostDuplicate({8, 7, 15, 1, 6, 1, 9, 15}, 1, 3));
}
""",
    versions=[
        dict(
            name='Check every nearby pair',
            idea='For each index, compare it with the next indexDiff elements.',
            approach=r"""
**Brute force.** For each `i`, compare `nums[i]` with `nums[i+1..i+indexDiff]` using `long long` differences.

* Time: **O(n · k)** — `k = indexDiff` comparisons per element.
* Space: **O(1)**.
""",
            code=r"""
class ContainsDuplicateIII {
public:
    bool containsNearbyAlmostDuplicate(const std::vector<int>& nums, int indexDiff, int valueDiff) {
        for (int i = 0; i < std::ssize(nums); ++i)
            for (int j = i + 1; j < std::ssize(nums) && j - i <= indexDiff; ++j)
                if (std::abs(static_cast<long long>(nums[i]) - nums[j]) <= valueDiff) return true;
        return false;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(nums, k, t) {
  A.step(`Compare every pair at most ${k} apart.`, A.arr('nums', nums), A.vars({ indexDiff: k, valueDiff: t }));
  for (let i = 0; i < nums.length; i++) for (let j = i + 1; j < nums.length && j - i <= k; j++) {
    const d = Math.abs(nums[i] - nums[j]);
    if (d <= t) { A.step(`|${nums[i]} − ${nums[j]}| = ${d} ≤ ${t}: true.`, A.arr('nums', nums, { hl: { [i]: 'ok', [j]: 'ok' } }), A.text('Result', 'true', 'ok')); return; }
    A.step(`|${nums[i]} − ${nums[j]}| = ${d} > ${t}.`, A.arr('nums', nums, { hl: { [i]: 'cur', [j]: 'bad' } }));
  }
  A.step('No pair qualifies.', A.text('Result', 'false', 'bad'));
}
A.scenario('Equal values', '[1,2,3,1], 3, 0', () => run([1, 2, 3, 1], 3, 0));
""",
        ),
        dict(
            name='Ordered window with std::set',
            idea='Keep the last indexDiff values sorted and ask for the smallest one at least nums[i] − valueDiff.',
            approach=r"""
**Balanced BST window.** Hold the last `indexDiff` values in a `std::set`. For the new value `v`, `lower_bound(v - valueDiff)` is the smallest
candidate that is not too small; if it is also at most `v + valueDiff`, return `true`.

* Time: **O(n log k)** — one ordered lookup, insert and delete per element.
* Space: **O(k)** — the window.
""",
            code=r"""
class ContainsDuplicateIII {
public:
    bool containsNearbyAlmostDuplicate(const std::vector<int>& nums, int indexDiff, int valueDiff) {
        std::set<long long> window;
        for (int i = 0; i < std::ssize(nums); ++i) {
            long long v = nums[i];
            auto c = window.lower_bound(v - valueDiff);
            if (c != window.end() && *c <= v + valueDiff) return true;
            window.insert(v);
            if (i >= indexDiff) window.erase(nums[i - indexDiff]);
        }
        return false;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(nums, k, t) {
  const win = [];
  A.step(`Keep the last ${k} values sorted. For each value v, look for the smallest one ≥ v − ${t}.`, A.arr('nums', nums), A.vars({ indexDiff: k, valueDiff: t }));
  for (let i = 0; i < nums.length; i++) {
    const v = nums[i], c = win.find(x => x >= v - t);
    if (c !== undefined && c <= v + t) { A.step(`ceiling(${v - t}) = ${c}, and ${c} ≤ ${v + t}: true.`, A.arr('nums', nums, { hl: { [i]: 'ok' } }), A.arr('sorted window', win, { hl: { [win.indexOf(c)]: 'ok' } }), A.text('Result', 'true', 'ok')); return; }
    win.push(v); win.sort((a, b) => a - b);
    if (i >= k) win.splice(win.indexOf(nums[i - k]), 1);
    A.step(`${c === undefined ? `Nothing ≥ ${v - t}` : `ceiling ${c} > ${v + t}`}. Add ${v}${i >= k ? `, drop ${nums[i - k]}` : ''}.`, A.arr('nums', nums, { hl: { [i]: 'cur' } }), A.arr('sorted window', win));
  }
  A.step('No pair qualifies.', A.text('Result', 'false', 'bad'));
}
A.scenario('Never close', '[1,5,9,1,5,9], 2, 3', () => run([1, 5, 9, 1, 5, 9], 2, 3));
""",
        ),
        dict(
            name='Buckets over a sliding window',
            idea='Buckets of width valueDiff + 1: two close values share a bucket or sit in neighbouring buckets.',
            approach=r"""
**Buckets.** Let `w = valueDiff + 1` and put value `v` in bucket `floorDiv(v, w)`. Two values in the same bucket differ by at most
`valueDiff`; values in buckets two or more apart differ by more. So for each new value, check its own bucket and the two neighbours. Keep
only the last `indexDiff` values in the map (one per bucket suffices, since a second one would already have returned `true`). Use `long long`
to avoid overflow.

* Time: **O(n)** — constant work per element.
* Space: **O(min(n, k))** — at most `indexDiff` buckets.
""",
            code=r"""
class ContainsDuplicateIII {
public:
    bool containsNearbyAlmostDuplicate(const std::vector<int>& nums, int indexDiff, int valueDiff) {
        long long w = static_cast<long long>(valueDiff) + 1;
        MyHashMap<long long, long long> buckets;
        for (int i = 0; i < std::ssize(nums); ++i) {
            long long v = nums[i], id = floorDiv(v, w);
            if (buckets.contains(id)) return true;
            std::optional<long long> lo = buckets.get(id - 1), hi = buckets.get(id + 1);
            if (lo.has_value() && v - *lo <= valueDiff) return true;
            if (hi.has_value() && *hi - v <= valueDiff) return true;
            buckets[id] = v;
            if (i >= indexDiff) buckets.erase(floorDiv(nums[i - indexDiff], w));
        }
        return false;
    }

private:
    /** Division that rounds down; the / operator rounds towards zero. */
    static long long floorDiv(long long a, long long b) { return a >= 0 ? a / b : (a + 1) / b - 1; }
};
""",
            trace=r"""
function run(nums, k, t) {
  const w = t + 1, b = new Map(), fd = v => Math.floor(v / w);
  A.step(`Bucket width ${w}: values in one bucket differ by at most ${t}. Keep only the last ${k} values.`, A.arr('nums', nums), A.vars({ indexDiff: k, valueDiff: t, width: w }));
  for (let i = 0; i < nums.length; i++) {
    const v = nums[i], id = fd(v), lo = b.get(id - 1), hi = b.get(id + 1);
    const win = { range: [Math.max(0, i - k), i], hl: { [i]: 'cur' } };
    if (b.has(id)) { A.step(`${v} goes to bucket ${id}, which already holds ${b.get(id)}. They differ by at most ${t}: true.`, A.arr('nums', nums, win), A.hashTable('bucket → value', b, { hl: id }), A.text('Result', 'true', 'ok')); return; }
    if (lo !== undefined && v - lo <= t) { A.step(`Neighbour bucket ${id - 1} holds ${lo}; ${v} − ${lo} ≤ ${t}: true.`, A.arr('nums', nums, win), A.hashTable('bucket → value', b, { hl: id - 1 }), A.text('Result', 'true', 'ok')); return; }
    if (hi !== undefined && hi - v <= t) { A.step(`Neighbour bucket ${id + 1} holds ${hi}; ${hi} − ${v} ≤ ${t}: true.`, A.arr('nums', nums, win), A.hashTable('bucket → value', b, { hl: id + 1 }), A.text('Result', 'true', 'ok')); return; }
    b.set(id, v);
    let note = '';
    if (i >= k) { const old = nums[i - k]; b.delete(fd(old)); note = ` ${old} leaves the window.`; }
    A.step(`${v} → bucket ${id}; no close value nearby. Store it.${note}`, A.arr('nums', nums, win), A.hashTable('bucket → value', b, { hl: id }));
  }
  A.step('No pair is close enough in both index and value.', A.text('Result', 'false', 'bad'));
}
A.scenario('Equal values', '[1,2,3,1], 3, 0', () => run([1, 2, 3, 1], 3, 0));
A.scenario('Never close', '[1,5,9,1,5,9], 2, 3', () => run([1, 5, 9, 1, 5, 9], 2, 3));
""",
        ),
    ],
)
