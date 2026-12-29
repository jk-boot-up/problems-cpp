"""41. First Missing Positive"""

PROBLEM = dict(
    num=41,
    slug='first-missing-positive',
    title='First Missing Positive',
    diff='Hard',
    topic='Arrays & Hashing',
    spec=r"""
Return the smallest **positive** integer that does not appear in the unsorted array `nums`, in O(n) time and O(1) extra space.

**Example**
```
[1,2,0] → 3,   [3,4,-1,1] → 2,   [7,8,9,11,12] → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`
""",
    test=r"""
static FirstMissingPositive solution;

TEST(examples) {
    expectEqual(3, solution.firstMissingPositive({1, 2, 0}));
    expectEqual(2, solution.firstMissingPositive({3, 4, -1, 1}));
    expectEqual(1, solution.firstMissingPositive({7, 8, 9, 11, 12}));
}

TEST(duplicatesAndFull) {
    expectEqual(2, solution.firstMissingPositive({1, 1}));
    expectEqual(4, solution.firstMissingPositive({3, 1, 2}));
}
""",
    versions=[
        dict(
            name='Hash set',
            idea='Store all numbers and ask for 1, 2, 3, …',
            approach=r"""
**Count upwards.** Among `n` numbers, one of the values 1 to `n + 1` must be missing, so the search ends after at most `n + 1` questions.

* Time: **O(n)** — building the set and the questions.
* Space: **O(n)** — the set.
""",
            code=r"""
class FirstMissingPositive {
public:
    int firstMissingPositive(const std::vector<int>& nums) {
        MyHashSet<int> present;
        for (int x : nums) present.insert(x);
        int candidate = 1;
        while (present.contains(candidate)) ++candidate;
        return candidate;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a) {
  const S = new Set(); A.step('Put all numbers into a set.', A.arr('nums', a)); a.forEach((x, i) => { S.add(x); A.step(`Add ${x}.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.hashTable('present', S, { hl: x })); }); for (let c = 1; ; c++) { const o = S.has(c); A.step(o ? `${c} is there.` : `${c} is missing.`, A.hashTable('present', S, { hl: o ? c : undefined }), A.vars({ candidate: c })); if (!o) { A.step(`${c}.`, A.text('Result', c, 'ok')); return; } }
}
A.scenario('Gap', '[3,4,-1,1]', () => run([3, 4, -1, 1]));
A.scenario('No gap', '[2,1,3]', () => run([2, 1, 3]));
""",
        ),
        dict(
            name='Cyclic placement',
            idea='Use the array itself as a hash table: put every value v in 1..n at index v − 1, then find the first misplaced slot.',
            approach=r"""
**Place each value at its own index.** The answer is in `1..n+1`. For every slot, while `nums[i]` is in `1..n` and not already at
index `nums[i] - 1`, swap it there. Afterwards the first index `i` with `nums[i] != i + 1` gives the answer `i + 1`; if none, `n + 1`.

* Time: **O(n)** — every swap puts one value in its final place.
* Space: **O(1)** — the array is reused.
""",
            code=r"""
class FirstMissingPositive {
public:
    int firstMissingPositive(const std::vector<int>& nums) {
        std::vector<int> a = nums;
        int n = std::ssize(a);
        for (int i = 0; i < n; ++i) {
            while (a[i] >= 1 && a[i] <= n && a[a[i] - 1] != a[i]) {
                int j = a[i] - 1, t = a[j];
                a[j] = a[i];
                a[i] = t;
            }
        }
        for (int i = 0; i < n; ++i) {
            if (a[i] != i + 1) return i + 1;
        }
        return n + 1;
    }
};
""",
            trace=r"""
function run(nums) {
  const a = nums.slice(), n = a.length;
  A.step(`The answer is between 1 and ${n + 1}. Try to put each value v at index v − 1.`, A.arr('nums', a));
  for (let i = 0; i < n; i++) while (a[i] >= 1 && a[i] <= n && a[a[i] - 1] !== a[i]) { const j = a[i] - 1; [a[i], a[j]] = [a[j], a[i]]; A.step(`Send ${a[j]} to its home index ${j}.`, A.arr('nums', a, { hl: { [j]: 'ok', [i]: 'cur' } })); }
  const hl = a.map((v, i) => [i, v === i + 1 ? 'ok' : 'bad']);
  for (let i = 0; i < n; i++) if (a[i] !== i + 1) { A.step(`Index ${i} should hold ${i + 1} but holds ${a[i]}. So ${i + 1} is missing.`, A.arr('nums', a, { hl }), A.text('Result', i + 1, 'ok')); return; }
  A.step(`Every slot holds its own number, so the answer is ${n + 1}.`, A.arr('nums', a, { hl }), A.text('Result', n + 1, 'ok'));
}
A.scenario('Missing 2', 'nums = [3,4,-1,1]', () => run([3, 4, -1, 1]));
A.scenario('All large', 'nums = [7,8,9,11,12]', () => run([7, 8, 9, 11, 12]));
""",
        ),
    ],
)
