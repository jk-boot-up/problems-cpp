"""898. Bitwise ORs of Subarrays"""

PROBLEM = dict(
    num=898,
    slug='bitwise-ors-of-subarrays',
    title='Bitwise ORs of Subarrays',
    diff='Medium',
    topic='Bit Manipulation',
    spec=r"""
Return the number of different values of the bitwise OR over all non-empty subarrays of `arr`.

**Example**
```
[0]     → 1
[1,1,2] → 3   (1, 2, 3)
[1,2,4] → 6
```

**Constraints**
* `1 <= arr.length <= 5 * 10^4`, `0 <= arr[i] <= 10^9`
""",
    test=r"""
static SubarrayBitwiseOrs solution;

TEST(examples) {
    expectEqual(1, solution.subarrayBitwiseORs({0}));
    expectEqual(3, solution.subarrayBitwiseORs({1, 1, 2}));
    expectEqual(6, solution.subarrayBitwiseORs({1, 2, 4}));
    expectEqual(6, solution.subarrayBitwiseORs({3, 8, 4}));
}
""",
    versions=[
        dict(
            name='All subarrays',
            idea='Extend every start and put each OR value into a set.',
            approach=r"""
**Brute force.** The OR of a longer subarray is the previous one OR the new element.

* Time: **O(n²)** — all subarrays.
* Space: **O(n · 31)** — the different values.
""",
            code=r"""
class SubarrayBitwiseOrs {
public:
    int subarrayBitwiseORs(const std::vector<int>& arr) {
        MyHashSet<int> all;
        for (int i = 0; i < std::ssize(arr); ++i) {
            int or_ = 0;
            for (int j = i; j < std::ssize(arr); ++j) all.insert(or_ |= arr[j]);
        }
        return std::ssize(all);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const S = new Set(); A.step('Extend every start.', A.arr('arr', a)); for (let i = 0; i < a.length; i++) { let o = 0; for (let j = i; j < a.length; j++) { o |= a[j]; const w = !S.has(o); S.add(o); A.step(`From ${i} to ${j}: ${o}${w ? ', new' : ', known'}.`, A.arr('arr', a, { range: [i, j] }), A.arr('all values', [...S], { noIdx: true, hl: { [[...S].indexOf(o)]: w ? 'ok' : 'alt' } })); } } A.step(`${S.size} different values.`, A.text('Result', S.size, 'ok'));
}
A.scenario('Shared bits', '[5,1,6,4]', () => run([5, 1, 6, 4]));
""",
        ),
        dict(
            name='Values ending here',
            idea='The subarrays that end at one place have at most 31 different OR values.',
            approach=r"""
**Few values per end.** Extending a subarray to the left can only add bits, so for a fixed end there are at most 31 different values, one more per new bit. The values for the next end are `x` itself and every former value OR `x`. Equal ones are neighbours in this order, so a list without repeats is enough. A set collects all of them.

* Time: **O(n · 31)** — up to 31 values per element.
* Space: **O(n · 31)** — the collected values.
""",
            code=r"""
class SubarrayBitwiseOrs {
public:
    int subarrayBitwiseORs(const std::vector<int>& arr) {
        MyHashSet<int> all;
        std::vector<int> ending = {};
        for (int x : arr) {
            std::vector<int> next = {x};
            for (int y : ending)
                if ((y | x) != next.back()) next.push_back(y | x);
            for (int y : next) all.insert(y);
            ending = std::move(next);
        }
        return std::ssize(all);
    }
};
""",
            trace=r"""
function run(a) {
  let e = []; const S = new Set(); A.step('Collect the OR values of all subarrays that end at each place.', A.arr('arr', a)); a.forEach((x, i) => { const n = [x]; e.forEach(y => { if ((y | x) !== n.at(-1)) n.push(y | x); }); const w = n.filter(y => !S.has(y)); n.forEach(y => S.add(y)); A.step(`Ending at ${x}: ${n.join(', ')}. ${w.length ? `New: ${w.join(', ')}.` : 'Nothing new.'}`, A.arr('arr', a, { hl: { [i]: 'cur' } }), A.arr('values ending here', n, { noIdx: true }), A.arr('all values', [...S], { noIdx: true, hl: Object.fromEntries([...S].map((y, k) => [k, w.includes(y) ? 'ok' : ''])) })); e = n; }); A.step(`${S.size} different values.`, A.text('Result', S.size, 'ok'));
}
A.scenario('Separate bits', '[1,2,4]', () => run([1, 2, 4]));
A.scenario('Shared bits', '[5,1,6,4]', () => run([5, 1, 6, 4]));
""",
        ),
    ],
)
