"""3507. Minimum Pair Removal to Sort Array I"""

PROBLEM = dict(
    num=3507,
    slug='minimum-pair-removal-to-sort-array-i',
    title='Minimum Pair Removal to Sort Array I',
    diff='Easy',
    topic='Heap',
    spec=r"""
One operation takes the neighbouring pair with the smallest sum (the leftmost one on a tie) and replaces it by its sum. Return the number of operations until the array is non-decreasing.

**Example**
```
[5,2,3,1] → 2   ([5,2,4], then [5,6])
[1,2,2]   → 0
```

**Constraints**
* `1 <= n <= 50`, numbers from `-1000` to `1000`
""",
    test=r"""
static PairRemoval solution;

TEST(examples) {
    expectEqual(2, solution.minimumPairRemoval({5, 2, 3, 1}));
    expectEqual(0, solution.minimumPairRemoval({1, 2, 2}));
    expectEqual(1, solution.minimumPairRemoval({2, 1}));
    expectEqual(0, solution.minimumPairRemoval({7}));
    expectEqual(4, solution.minimumPairRemoval({3, -2, 4, -5, 1}));
}
""",
    versions=[
        dict(
            name='Search and shift',
            idea='Look for the smallest pair in the whole list in every round.',
            approach=r"""
**Simulation.** With at most 50 numbers, this is completely sufficient. Each round tests whether the list is sorted and finds the leftmost smallest pair.

* Time: **O(n²)** — up to `n - 1` rounds over the list.
* Space: **O(n)** — the list.
""",
            code=r"""
class PairRemoval {
public:
    int minimumPairRemoval(const std::vector<int>& nums) {
        std::vector<int> list = nums;
        for (int operations = 0;; ++operations) {
            if (std::is_sorted(list.begin(), list.end())) return operations;
            int best = 0;
            for (int i = 0; i + 1 < std::ssize(list); ++i) {
                if (list[i] + list[i + 1] < list[best] + list[best + 1]) best = i;
            }
            list[best] += list[best + 1];
            list.erase(list.begin() + best + 1);
        }
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  let o = 0; a = a.slice(); A.step('Merge the smallest pair until the list is sorted.', A.arr('list', a)); while (a.some((x, i) => i + 1 < a.length && x > a[i + 1])) { const S = a.slice(1).map((x, i) => a[i] + x), m = Math.min(...S), k = S.indexOf(m); A.step(`Not sorted. The smallest sum is ${a[k]} + ${a[k + 1]} = ${m}.`, A.arr('list', a, { hl: { [k]: 'cur', [k + 1]: 'cur' } }), A.arr('sums', S, { hl: { [k]: 'ok' } })); a.splice(k, 2, m); o++; A.step(`Replace both by ${m}.`, A.arr('list', a, { hl: { [k]: 'ok' } }), A.vars({ operations: o })); } A.step('The list is sorted.', A.arr('list', a)); A.step(`${o} operation${o === 1 ? '' : 's'}.`, A.text('Result', o, 'ok'));
}
A.scenario('Two merges', '[5,2,3,1]', () => run([5, 2, 3, 1]));
A.scenario('Negative numbers', '[3,-2,4,-5,1]', () => run([3, -2, 4, -5, 1]));
""",
        ),
        dict(
            name='Heap and linked neighbours',
            idea='A heap finds the smallest pair; links to both neighbours make each merge cheap.',
            approach=r"""
**Only local changes.** Count the places where a number is larger than the next one; the array is sorted when there are none. A merge changes only the pairs around it. Old heap entries are not removed: when an entry comes up whose left number is gone or whose sum is no longer right, skip it.

* Time: **O(n log n)** — each merge adds at most two heap entries.
* Space: **O(n)** — heap and links.
""",
            code=r"""
class PairRemoval {
public:
    int minimumPairRemoval(const std::vector<int>& nums) {
        int n = std::ssize(nums), falls = 0, operations = 0;
        std::vector<long long> value(n);
        std::vector<int> before(n);
        std::vector<int> after(n);
        std::vector<bool> gone(n);
        auto pairsOrder = [](const std::vector<long long>& a, const std::vector<long long>& b) {
            return a[0] != b[0] ? a[0] > b[0] : a[1] > b[1];
        };
        std::priority_queue<std::vector<long long>, std::vector<std::vector<long long>>, decltype(pairsOrder)> pairs(
            pairsOrder);
        for (int i = 0; i < n; ++i) {
            value[i] = nums[i];
            before[i] = i - 1;
            after[i] = i + 1;
            if (i + 1 < n) pairs.push({static_cast<long long>(nums[i]) + nums[i + 1], i});
            if (i + 1 < n && nums[i] > nums[i + 1]) ++falls;
        }
        while (falls > 0) {
            std::vector<long long> pair = pairs.top();
            pairs.pop();
            int i = static_cast<int>(pair[1]), j = after[i];
            if (gone[i] || j == n || value[i] + value[j] != pair[0]) continue;  // outdated
            int left = before[i], right = after[j];
            if (left >= 0 && value[left] > value[i]) --falls;
            if (value[i] > value[j]) --falls;
            if (right < n && value[j] > value[right]) --falls;
            value[i] = pair[0];
            gone[j] = true;
            after[i] = right;
            if (right < n) before[right] = i;
            ++operations;
            if (left >= 0) {
                if (value[left] > value[i]) ++falls;
                pairs.push({value[left] + value[i], left});
            }
            if (right < n) {
                if (value[i] > value[right]) ++falls;
                pairs.push({value[i] + value[right], i});
            }
        }
        return operations;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length, V = a.slice(), G = {}, H = []; let o = 0; const L = () => V.map((_, i) => i).filter(i => !G[i]), F = () => { const l = L(); return l.filter((i, k) => k + 1 < l.length && V[i] > V[l[k + 1]]).length; }, S = (h, p = []) => [A.arr('values', V.map((x, i) => (G[i] ? '' : x)), { hl: h }), A.arr('heap: sum at index', H.slice().sort((x, y) => x[0] - y[0] || x[1] - y[1]).map(e => `${e[0]} at ${e[1]}`), { noIdx: true, hl: { 0: 'cur' } }), A.vars({ falls: F(), operations: o })]; for (let i = 0; i + 1 < n; i++) H.push([a[i] + a[i + 1], i]); A.step('Put all neighbouring sums into the heap.', S({})); while (F()) { H.sort((x, y) => x[0] - y[0] || x[1] - y[1]); const [s, i] = H.shift(), l = L(), k = l.indexOf(i), j = l[k + 1]; if (k < 0 || j === undefined || V[i] + V[j] !== s) { A.step(`The entry ${s} at ${i} is outdated: skip it.`, S({})); continue; } const p = V[i], q = V[j]; V[i] = s; G[j] = true; o++; const m = L(), t = m.indexOf(i); if (t) H.push([V[m[t - 1]] + s, m[t - 1]]); if (t + 1 < m.length) H.push([s + V[m[t + 1]], i]); A.step(`Smallest pair ${p} + ${q} = ${s}. Add the new neighbouring sums.`, S({ [i]: 'ok', [j]: 'bad' })); } A.step('No number is larger than the next one.', A.arr('values', L().map(i => V[i]), { noIdx: true })); A.step(`${o} operation${o === 1 ? '' : 's'}.`, A.text('Result', o, 'ok'));
}
A.scenario('Two merges', '[5,2,3,1]', () => run([5, 2, 3, 1]));
A.scenario('Outdated entries', '[3,-2,4,-5,1]', () => run([3, -2, 4, -5, 1]));
""",
        ),
    ],
)
