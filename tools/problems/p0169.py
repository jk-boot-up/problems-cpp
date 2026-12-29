"""169. Majority Element"""

PROBLEM = dict(
    num=169,
    slug='majority-element',
    title='Majority Element',
    diff='Easy',
    topic='Array / String',
    spec=r"""
Given an array `nums` of size `n`, return the **majority element**: the value that appears more than `⌊n / 2⌋` times.
You may assume a majority element always exists.

**Example 1**
```
Input:  nums = [3,2,3]
Output: 3
```

**Example 2**
```
Input:  nums = [2,2,1,1,1,2,2]
Output: 2
```

**Constraints**
* `1 <= n <= 5 * 10^4`
* `-10^9 <= nums[i] <= 10^9`

**Follow-up:** solve it in linear time and O(1) space.
""",
    test=r"""
static MajorityElement solution;

TEST(example1) { expectEqual(3, solution.majorityElement({3, 2, 3})); }

TEST(example2) { expectEqual(2, solution.majorityElement({2, 2, 1, 1, 1, 2, 2})); }

TEST(single) { expectEqual(-7, solution.majorityElement({-7})); }
""",
    versions=[
        dict(
            name='Hash map counting',
            idea='Count every value in a hash map; return the first one whose count passes n / 2.',
            approach=r"""
**Count occurrences.** Increment `count[x]` for each value; as soon as a count exceeds `n / 2`, that value is the answer.

* Time: **O(n)** — one pass with O(1) map updates.
* Space: **O(n)** — up to n distinct keys in the map.
""",
            code=r"""
class MajorityElement {
public:
    int majorityElement(const std::vector<int>& nums) {
        MyHashMap<int, int> count;
        for (int x : nums) {
            if ((++count[x]) > std::ssize(nums) / 2) {
                return x;
            }
        }
        throw std::invalid_argument("No majority element");
    }
};
""",
            trace=r"""
function run(a) {
  const c = new Map();
  A.step(`Count each value. The majority must appear more than ${Math.floor(a.length / 2)} times.`, A.arr('nums', a), A.hashTable('count', c));
  for (let i = 0; i < a.length; i++) {
    c.set(a[i], (c.get(a[i]) || 0) + 1);
    const done = c.get(a[i]) > a.length / 2;
    A.step(`${a[i]} has now been seen ${c.get(a[i])} time${c.get(a[i]) > 1 ? 's' : ''}.${done ? ' That is more than half, so it is the answer.' : ''}`, A.arr('nums', a, { hl: { [i]: done ? 'ok' : 'cur' } }), A.hashTable('count', c));
    if (done) { A.step(`The majority element is ${a[i]}.`, A.text('Result', a[i], 'ok')); return; }
  }
}
A.scenario('Majority spread out', 'nums = [2,2,1,1,1,2,2]', () => run([2, 2, 1, 1, 1, 2, 2]));
""",
        ),
        dict(
            name='Sort and take the middle',
            idea='After sorting, the majority value always covers the middle index.',
            approach=r"""
**Sort.** A value that fills more than half of the array must cover index `n / 2` once sorted.

* Time: **O(n log n)** — sorting.
* Space: **O(log n)** — the sort's recursion stack.
""",
            code=r"""
class MajorityElement {
public:
    int majorityElement(const std::vector<int>& nums) {
        std::vector<int> sorted = nums;
        std::sort(sorted.begin(), sorted.end());
        return sorted[std::ssize(sorted) / 2];
    }
};
""",
            tc='nlogn',
            sc='log',
            trace=r"""
function run(a) {
  const s = a.slice().sort((x, y) => x - y), mid = Math.floor(s.length / 2);
  A.step('Sort the values. Equal values end up next to each other.', A.arr('nums', a), A.arr('sorted', s));
  A.step(`The majority fills more than half of the array, so whatever its position, it covers the middle index ${mid}.`, A.arr('sorted', s, { ptr: [[mid, 'mid']], hl: s.map((v, i) => [i, v === s[mid] ? 'sel' : 'dim']).concat([[mid, 'ok']]) }));
  A.step(`The majority element is ${s[mid]}.`, A.text('Result', s[mid], 'ok'));
}
A.scenario('Majority spread out', 'nums = [2,2,1,1,1,2,2]', () => run([2, 2, 1, 1, 1, 2, 2]));
A.scenario('Majority is small', 'nums = [1,3,1,1,2]', () => run([1, 3, 1, 1, 2]));
""",
        ),
        dict(
            name='Boyer–Moore voting',
            idea='Boyer–Moore voting: the majority value survives when every vote is cancelled by a different value.',
            approach=r"""
**Boyer–Moore voting.** Keep a `candidate` and a `count`. When `count` is 0, adopt the current value as the candidate.
A matching value adds a vote, a different value removes one. Each different value cancels one copy of the majority,
but the majority has more copies than all other values together, so it is the candidate left at the end.

* Time: **O(n)** — one pass over the votes.
* Space: **O(1)** — just a candidate and a counter, no hash map.
""",
            code=r"""
class MajorityElement {
public:
    int majorityElement(const std::vector<int>& nums) {
        int candidate = 0, count = 0;
        for (int x : nums) {
            if (count == 0) {
                candidate = x;
            }
            count += (x == candidate) ? 1 : -1;
        }
        return candidate;
    }
};
""",
            trace=r"""
function run(a) {
  let cand = null, count = 0;
  A.step('Boyer–Moore voting: keep one candidate and a vote count. A matching value adds a vote; a different value cancels one.', A.arr('nums', a), A.vars({ candidate: '-', count }));
  a.forEach((x, i) => {
    let msg = '';
    if (count === 0) { cand = x; msg = `The count is 0, so ${x} becomes the new candidate. `; }
    if (x === cand) { count++; msg += `${x} matches the candidate, so count rises to ${count}.`; }
    else { count--; msg += `${x} differs from candidate ${cand}, cancelling one vote. Count is ${count}.`; }
    A.step(msg, A.arr('nums', a, { ptr: [[i, 'i']], hl: a.map((v, t) => [t, t < i ? 'dim' : t === i ? (x === cand ? 'ok' : 'bad') : '']) }), A.vars({ candidate: cand, count }));
  });
  A.step(`The candidate left standing is ${cand}: the majority element.`, A.arr('nums', a, { hl: a.map((v, i) => [i, v === cand ? 'ok' : 'dim']) }), A.text('Result', cand, 'ok'));
}
A.scenario('Majority spread out', 'nums = [2,2,1,1,1,2,2]', () => run([2, 2, 1, 1, 1, 2, 2]));
A.scenario('Candidate changes', 'nums = [1,3,3,1,3]', () => run([1, 3, 3, 1, 3]));
A.scenario('Edge: single value', 'nums = [5]', () => run([5]));
""",
        ),
    ],
)
