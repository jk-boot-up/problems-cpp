"""697. Degree of an Array"""

PROBLEM = dict(
    num=697,
    slug='degree-of-an-array',
    title='Degree of an Array',
    diff='Easy',
    topic='Hashmap',
    spec=r"""
The degree of an array is the highest number of times any value occurs. Return the length of the shortest contiguous subarray of `nums` with the same degree as `nums`.

**Example**
```
[1,2,2,3,1]      → 2
[1,2,2,3,1,4,2]  → 6
```

**Constraints**
* `1 <= nums.length <= 50000`, `0 <= nums[i] < 50000`
""",
    test=r"""
static DegreeOfArray solution;

TEST(examples) {
    expectEqual(2, solution.findShortestSubArray({1, 2, 2, 3, 1}));
    expectEqual(6, solution.findShortestSubArray({1, 2, 2, 3, 1, 4, 2}));
    expectEqual(1, solution.findShortestSubArray({7}));
    expectEqual(1, solution.findShortestSubArray({1, 2, 3}));
}
""",
    versions=[
        dict(
            name='Measure every subarray',
            idea='Count values from every start and stop when the degree of the whole array is reached.',
            approach=r"""
**Brute force.** First find the degree. Then extend from each start, counting values, until some count equals the degree.

* Time: **O(n²)** — every start and end.
* Space: **O(n)** — the counts.
""",
            code=r"""
class DegreeOfArray {
public:
    int findShortestSubArray(const std::vector<int>& nums) {
        int degree = 0, best = std::ssize(nums);
        MyHashMap<int, int> all;
        for (int x : nums) degree = std::max(degree, ++all[x]);
        for (int i = 0; i < std::ssize(nums); ++i) {
            MyHashMap<int, int> count;
            for (int j = i; j < std::ssize(nums); ++j) {
                if ((++count[nums[j]]) == degree) {
                    best = std::min(best, j - i + 1);
                    break;
                }
            }
        }
        return best;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const all = {}; a.forEach(x => (all[x] = (all[x] || 0) + 1)); const d = Math.max(...Object.values(all)); let best = a.length; A.step(`The degree of the array is ${d}.`, A.arr('nums', a), A.map('count', all));
  a.forEach((_, i) => { const c = {}; let j = i; for (; j < a.length; j++) if ((c[a[j]] = (c[a[j]] || 0) + 1) === d) break; const ok = j < a.length; if (ok) best = Math.min(best, j - i + 1); A.step(ok ? `From ${i}, degree ${d} is reached at ${j}: length ${j - i + 1}.` : `From ${i}, degree ${d} is never reached.`, A.arr('nums', a, { range: [i, Math.min(j, a.length - 1)], hl: { [i]: ok ? 'ok' : 'bad' } }), A.vars({ best })); });
  A.step(`Shortest: ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Two values tie', '[1,2,2,3,1]', () => run([1, 2, 2, 3, 1]));
""",
        ),
        dict(
            name='First index and count per value',
            idea='The shortest subarray with the full degree runs from the first to the last copy of a most frequent value.',
            approach=r"""
**First to last copy.** A subarray with the same degree must hold every copy of one of the most frequent values, so its shortest form starts at the first copy and ends at the last. Record the first index and count while
scanning; whenever a value sets a new highest count, or ties it with a shorter span, update the answer.

* Time: **O(n)** — one pass.
* Space: **O(n)** — two maps.
""",
            code=r"""
class DegreeOfArray {
public:
    int findShortestSubArray(const std::vector<int>& nums) {
        MyHashMap<int, int> first;
        MyHashMap<int, int> count;
        int degree = 0, best = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            first.putIfAbsent(nums[i], i);
            int c = ++count[nums[i]], length = i - first.at(nums[i]) + 1;
            if (c > degree || (c == degree && length < best)) {
                degree = c;
                best = length;
            }
        }
        return best;
    }
};
""",
            trace=r"""
function run(a) {
  const f = {}, c = {}; let d = 0, best = 0; A.step('Remember where each value first appears and how often it has been seen.', A.arr('nums', a));
  a.forEach((x, i) => { f[x] ??= i; c[x] = (c[x] || 0) + 1; const l = i - f[x] + 1, w = c[x] > d || (c[x] === d && l < best); if (w) { d = c[x]; best = l; } A.step(`${x} seen ${c[x]} time${c[x] > 1 ? 's' : ''}, spanning ${l}. ${w ? 'New best.' : 'No improvement.'}`, A.arr('nums', a, { range: [f[x], i], hl: { [i]: w ? 'ok' : 'cur' } }), A.map('count', c), A.vars({ degree: d, best })); });
  A.step(`Shortest subarray with degree ${d}: length ${best}.`, A.text('Result', best, 'ok'));
}
A.scenario('Two values tie', '[1,2,2,3,1]', () => run([1, 2, 2, 3, 1]));
A.scenario('One clear winner', '[1,2,2,3,1,4,2]', () => run([1, 2, 2, 3, 1, 4, 2]));
""",
        ),
    ],
)
