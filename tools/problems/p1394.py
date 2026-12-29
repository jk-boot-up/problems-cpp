"""1394. Find Lucky Integer in an Array"""

PROBLEM = dict(
    num=1394,
    slug='find-lucky-integer-in-an-array',
    title='Find Lucky Integer in an Array',
    diff='Easy',
    topic='Counting',
    spec=r"""
An integer is lucky if it occurs exactly as often as its value. Return the largest lucky integer in `arr`, or -1.

**Example**
```
[2,2,3,4]     → 2
[1,2,2,3,3,3] → 3
[2,2,2,3,3]   → -1
```

**Constraints**
* `1 <= arr.length <= 500`, `1 <= arr[i] <= 500`
""",
    test=r"""
static LuckyInteger solution;

TEST(examples) {
    expectEqual(2, solution.findLucky({2, 2, 3, 4}));
    expectEqual(3, solution.findLucky({1, 2, 2, 3, 3, 3}));
    expectEqual(-1, solution.findLucky({2, 2, 2, 3, 3}));
    expectEqual(-1, solution.findLucky({500}));
}
""",
    versions=[
        dict(
            name='Sort and measure groups',
            idea='Equal values stand together; the first lucky group from the right wins.',
            approach=r"""
**Runs in a sorted array.** Go from the right and measure the length of each group of equal values.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the copy.
""",
            code=r"""
class LuckyInteger {
public:
    int findLucky(const std::vector<int>& arr) {
        std::vector<int> a = arr;
        std::sort(a.begin(), a.end());
        for (int end = std::ssize(a) - 1; end >= 0;) {
            int start = end;
            while (start >= 0 && a[start] == a[end]) --start;
            if (end - start == a[end]) return a[end];
            end = start;
        }
        return -1;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(a) {
  A.step('The numbers in the given order.', A.arr('arr', a)); a = a.slice().sort((x, y) => x - y); A.step('Sort them.', A.arr('sorted', a)); for (let e = a.length - 1; e >= 0;) { let s = e; while (s >= 0 && a[s] === a[e]) s--; const o = e - s === a[e]; A.step(`Group of ${a[e]}: length ${e - s}${o ? ', lucky' : ''}.`, A.arr('sorted', a, { range: [s + 1, e], hl: Object.fromEntries([...Array(e - s).keys()].map(k => [e - k, o ? 'ok' : 'bad'])) })); if (o) { A.step(`Largest lucky integer: ${a[e]}.`, A.text('Result', a[e], 'ok')); return; } e = s; } A.step('There is no lucky integer.', A.text('Result', -1, 'bad'));
}
A.scenario('Larger groups fail', '[4,2,3,2,4]', () => run([4, 2, 3, 2, 4]));
""",
        ),
        dict(
            name='Count, then search from the top',
            idea='Compare each value with its own counter, starting with the largest.',
            approach=r"""
**Counters.** A value larger than `n` can never be lucky, so `n + 1` counters are enough. Go from the largest index down; the first one with `count[v] == v` is the answer.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the counters.
""",
            code=r"""
class LuckyInteger {
public:
    int findLucky(const std::vector<int>& arr) {
        std::vector<int> count(arr.size() + 1);
        for (int x : arr)
            if (x <= std::ssize(arr)) ++count[x];
        for (int v = std::ssize(arr); v > 0; --v)
            if (count[v] == v) return v;
        return -1;
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length, c = new Array(n + 1).fill(0); A.step('One counter for each value up to n.', A.arr('arr', a), A.arr('count', c)); a.forEach((x, i) => { if (x <= n) c[x]++; A.step(x <= n ? `Count ${x}.` : `${x} is larger than ${n} and cannot be lucky.`, A.arr('arr', a, { hl: { [i]: 'cur' } }), A.arr('count', c, { hl: { [x]: 'cur' } })); }); for (let v = n; v > 0; v--) { const o = c[v] === v; A.step(`${v} occurs ${c[v]} time${c[v] === 1 ? '' : 's'}${o ? ': lucky' : ''}.`, A.arr('count', c, { hl: { [v]: o ? 'ok' : 'bad' } })); if (o) { A.step(`Largest lucky integer: ${v}.`, A.text('Result', v, 'ok')); return; } } A.step('There is no lucky integer.', A.text('Result', -1, 'bad'));
}
A.scenario('Two lucky integers', '[1,2,2,3,3,3]', () => run([1, 2, 2, 3, 3, 3]));
A.scenario('None', '[2,2,2,3,3]', () => run([2, 2, 2, 3, 3]));
""",
        ),
    ],
)
