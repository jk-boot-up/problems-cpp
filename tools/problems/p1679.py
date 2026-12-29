"""1679. Max Number of K-Sum Pairs"""

PROBLEM = dict(
    num=1679,
    slug='max-number-of-k-sum-pairs',
    title='Max Number of K-Sum Pairs',
    diff='Medium',
    topic='Arrays & Hashing',
    spec=r"""
In one operation, remove two numbers whose sum is `k`. Return the maximum number of operations.

**Example**
```
nums = [1,2,3,4], k = 5   → 2
nums = [3,1,3,4,3], k = 6 → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`
""",
    test=r"""
static MaxKSumPairs solution;

TEST(examples) {
    expectEqual(2, solution.maxOperations({1, 2, 3, 4}, 5));
    expectEqual(1, solution.maxOperations({3, 1, 3, 4, 3}, 6));
}
""",
    versions=[
        dict(
            name='Search a partner each time',
            idea='For every unused number, look for a second one that completes the sum.',
            approach=r"""
**Brute force.** Used numbers are marked. It does not matter which partner is taken, since all partners have the same value.

* Time: **O(n²)** — one search per number.
* Space: **O(n)** — the marks.
""",
            code=r"""
class MaxKSumPairs {
public:
    int maxOperations(const std::vector<int>& nums, int k) {
        std::vector<bool> used(nums.size());
        int pairs = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            for (int j = i + 1; j < std::ssize(nums) && !used[i]; ++j) {
                if (used[j] || nums[i] + nums[j] != k) continue;
                used[i] = used[j] = true;
                ++pairs;
            }
        }
        return pairs;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, k) {
  const U = {}; let p = 0; A.step(`Search pairs with the sum ${k}.`, A.arr('nums', a)); for (let i = 0; i < a.length; i++) { if (U[i]) { A.step(`${a[i]} at ${i} is already used.`, A.arr('nums', a, { hl: { ...U, [i]: 'alt' } }), A.vars({ pairs: p })); continue; } let j = i + 1; while (j < a.length && (U[j] || a[i] + a[j] !== k)) j++; const o = j < a.length; if (o) p++; A.step(o ? `${a[i]} + ${a[j]} = ${k}: a pair.` : `${a[i]} finds no ${k - a[i]} behind it.`, A.arr('nums', a, { hl: { ...U, [i]: o ? 'ok' : 'bad', ...(o ? { [j]: 'ok' } : {}) } }), A.vars({ pairs: p })); if (o) U[i] = U[j] = 'sel'; } A.step(`${p} pair${p === 1 ? '' : 's'}.`, A.text('Result', p, 'ok'));
}
A.scenario('Two pairs', '[1,2,3,4], k = 5', () => run([1, 2, 3, 4], 5));
A.scenario('Repeated numbers', '[3,1,3,4,3], k = 6', () => run([3, 1, 3, 4, 3], 6));
""",
        ),
        dict(
            name='Sort and close in',
            idea='Two pointers from both ends find all pairs.',
            approach=r"""
**Two pointers.** If the sum is too small, only a larger left number helps; if it is too large, only a smaller right one. A hit uses up both numbers.

* Time: **O(n log n)** — sorting; the walk is linear.
* Space: **O(1)** — sorted in place; the sort needs O(log n) of stack.
""",
            code=r"""
class MaxKSumPairs {
public:
    int maxOperations(std::vector<int> nums, int k) {
        std::sort(nums.begin(), nums.end());
        int left = 0, right = std::ssize(nums) - 1, pairs = 0;
        while (left < right) {
            int sum = nums[left] + nums[right];
            if (sum == k) ++pairs;
            if (sum <= k) ++left;
            if (sum >= k) --right;
        }
        return pairs;
    }
};
""",
            tc='nlogn',
            sc='1',
            trace=r"""
function run(a, k) {
  a = a.slice().sort((x, y) => x - y); let l = 0, r = a.length - 1, p = 0; A.step(`Sort and search pairs with the sum ${k}.`, A.arr('nums', a)); while (l < r) { const s = a[l] + a[r], o = s === k; if (o) p++; A.step(`${a[l]} + ${a[r]} = ${s}: ${o ? 'a pair, move both' : s < k ? 'too small, move the left pointer' : 'too large, move the right pointer'}.`, A.arr('nums', a, { range: [l, r], hl: { [l]: o ? 'ok' : s < k ? 'bad' : 'cur', [r]: o ? 'ok' : s > k ? 'bad' : 'cur' } }), A.vars({ pairs: p })); if (s <= k) l++; if (s >= k) r--; } A.step(`${p} pair${p === 1 ? '' : 's'}.`, A.text('Result', p, 'ok'));
}
A.scenario('Two pairs', '[1,2,3,4], k = 5', () => run([1, 2, 3, 4], 5));
A.scenario('Repeated numbers', '[3,1,3,4,3], k = 6', () => run([3, 1, 3, 4, 3], 6));
""",
        ),
        dict(
            name='Hash map of waiting numbers',
            idea='For each number, if its partner k − x is waiting in the hash map, pair them; otherwise wait.',
            approach=r"""
**Waiting counts.** Keep counts of unpaired numbers in a `MyHashMap`. For each `x`, if `k - x` is waiting, pair them (decrement); otherwise
add `x` to the waiting counts.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the map.
""",
            code=r"""
class MaxKSumPairs {
public:
    int maxOperations(const std::vector<int>& nums, int k) {
        MyHashMap<int, int> waiting;
        int ops = 0;
        for (int x : nums) {
            int partner = waiting.getOrDefault(k - x, 0);
            if (partner > 0) {
                waiting[k - x] = partner - 1;
                ++ops;
            } else {
                ++waiting[x];
            }
        }
        return ops;
    }
};
""",
            trace=r"""
function run(a, k) {
  const w = new Map(); let ops = 0;
  a.forEach((x, i) => {
    const p = w.get(k - x) || 0;
    if (p) { w.set(k - x, p - 1); ops++; A.step(`${x} pairs with a waiting ${k - x}. Operations: ${ops}.`, A.arr('nums', a, { hl: { [i]: 'ok' } }), A.hashTable('waiting', w, { hl: k - x })); }
    else { w.set(x, (w.get(x) || 0) + 1); A.step(`${x} has no partner yet. It waits.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.hashTable('waiting', w, { hl: x })); }
  });
  A.step(`${ops} operations.`, A.text('Result', ops, 'ok'));
}
A.scenario('k = 6', 'nums = [3,1,3,4,3]', () => run([3, 1, 3, 4, 3], 6));
""",
        ),
    ],
)
