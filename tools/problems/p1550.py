"""1550. Three Consecutive Odds"""

PROBLEM = dict(
    num=1550,
    slug='three-consecutive-odds',
    title='Three Consecutive Odds',
    diff='Easy',
    topic='Array',
    spec=r"""
Return whether the array contains three consecutive odd numbers.

**Example**
```
[2,6,4,1]                → false
[1,2,34,3,4,5,7,23,12]   → true   (5, 7, 23)
```

**Constraints**
* up to `1000` numbers
""",
    test=r"""
static ThreeOdds solution;

TEST(examples) {
    expectFalse(solution.threeConsecutiveOdds({2, 6, 4, 1}));
    expectTrue(solution.threeConsecutiveOdds({1, 2, 34, 3, 4, 5, 7, 23, 12}));
    expectFalse(solution.threeConsecutiveOdds({1, 1}));
}
""",
    versions=[
        dict(
            name='Test each group of three',
            idea='Look at the last bit of three neighbours at once.',
            approach=r"""
**Bitwise AND.** The product of three numbers is odd only if all are odd; the AND of their last bits says the same without large numbers.

* Time: **O(n)** — one test per start.
* Space: **O(1)**
""",
            code=r"""
class ThreeOdds {
public:
    bool threeConsecutiveOdds(const std::vector<int>& arr) {
        for (int i = 2; i < std::ssize(arr); ++i)
            if ((arr[i - 2] & arr[i - 1] & arr[i] & 1) == 1) return true;
        return false;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(a) {
  A.step('Test all groups of three neighbours.', A.arr('arr', a)); for (let i = 2; i < a.length; i++) { const b = [i - 2, i - 1, i].map(j => a[j] & 1), o = b[0] & b[1] & b[2]; A.step(`Last bits ${b.join(', ')}: ${o ? 'all odd' : 'not all odd'}.`, A.arr('arr', a, { range: [i - 2, i], hl: Object.fromEntries(b.map((x, k) => [i - 2 + k, x ? 'ok' : 'bad'])) }), A.vars({ and: o })); if (o) { A.step('Found.', A.text('Result', true, 'ok')); return; } } A.step('No group fits.', A.vars({ groups: Math.max(0, a.length - 2) })); A.step('Not found.', A.text('Result', false, 'bad'));
}
A.scenario('Found late', '9 numbers', () => run([1, 2, 34, 3, 4, 5, 7, 23, 12]));
A.scenario('Not found', '4 numbers', () => run([2, 6, 4, 1]));
""",
        ),
        dict(
            name='Count the current run',
            idea='An odd number extends the run, an even one ends it.',
            approach=r"""
**One counter.** Stop as soon as the run has length 3.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class ThreeOdds {
public:
    bool threeConsecutiveOdds(const std::vector<int>& arr) {
        int run = 0;
        for (int x : arr) {
            run = x % 2 == 1 ? run + 1 : 0;
            if (run == 3) return true;
        }
        return false;
    }
};
""",
            trace=r"""
function run(a) {
  let r = 0; A.step('Count odd numbers in a row.', A.arr('arr', a), A.vars({ run: 0 })); for (let i = 0; i < a.length; i++) { const o = a[i] % 2; r = o ? r + 1 : 0; A.step(`${a[i]} is ${o ? `odd: run ${r}` : 'even: start again'}.`, A.arr('arr', a, { hl: { ...Object.fromEntries([...Array(r).keys()].map(k => [i - k, 'ok'])), ...(o ? {} : { [i]: 'bad' }) } }), A.vars({ run: r })); if (r === 3) { A.step('Three in a row.', A.text('Result', true, 'ok')); return; } } A.step('There are no three in a row.', A.text('Result', false, 'bad'));
}
A.scenario('Found late', '9 numbers', () => run([1, 2, 34, 3, 4, 5, 7, 23, 12]));
A.scenario('Not found', '4 numbers', () => run([2, 6, 4, 1]));
""",
        ),
    ],
)
