"""1295. Find Numbers with Even Number of Digits"""

PROBLEM = dict(
    num=1295,
    slug='find-numbers-with-even-number-of-digits',
    title='Find Numbers with Even Number of Digits',
    diff='Easy',
    topic='Math',
    spec=r"""
Return how many numbers in `nums` have an even number of digits.

**Example**
```
[12,345,2,6,7896] → 2,   [555,901,482,1771] → 1
```

**Constraints**
* `1 <= nums[i] <= 10^5`
""",
    test=r"""
static EvenNumberOfDigits solution;

TEST(examples) {
    expectEqual(2, solution.findNumbers({12, 345, 2, 6, 7896}));
    expectEqual(1, solution.findNumbers({555, 901, 482, 1771}));
    expectEqual(1, solution.findNumbers({100000}));
}
""",
    versions=[
        dict(
            name='Length of the text',
            idea='Convert each number to text and look at the length.',
            approach=r"""
**Shortest code.** The numbers are positive, so the length of the text is the number of digits.

* Time: **O(n · log M)** — one text with `log M` digits per number, `M` is the largest number; the chart shows the class for bounded numbers.
* Space: **O(log M)** — one text.
""",
            code=r"""
class EvenNumberOfDigits {
public:
    int findNumbers(const std::vector<int>& nums) {
        int count = 0;
        for (int x : nums)
            if (std::ssize(std::to_string(x)) % 2 == 0) ++count;
        return count;
    }
};
""",
            tc='n',
            sc='logn',
            trace=r"""
function run(a) {
  let c = 0; A.step('Write each number as text.', A.arr('nums', a)); a.forEach((x, i) => { const l = String(x).length, o = l % 2 === 0; if (o) c++; A.step(`"${x}" has ${l} character${l > 1 ? 's' : ''}: ${o ? 'even' : 'odd'}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.chars('text', String(x)), A.vars({ count: c })); }); A.step(`${c}.`, A.text('Result', c, 'ok'));
}
A.scenario('Two of five', '[12,345,2,6,7896]', () => run([12, 345, 2, 6, 7896]));
A.scenario('One of four', '[555,901,482,1771]', () => run([555, 901, 482, 1771]));
""",
        ),
        dict(
            name='Digit counting',
            idea="Count each number's digits by repeated division by 10.",
            approach=r"""
**Divide by 10.** Count digits for each number and check parity.

* Time: **O(n log M)** — M is the largest value.
* Space: **O(1)** — counters.
""",
            code=r"""
class EvenNumberOfDigits {
public:
    int findNumbers(const std::vector<int>& nums) {
        int count = 0;
        for (int x : nums) {
            int digits = 0;
            for (int v = x; v > 0; v /= 10) ++digits;
            if (digits % 2 == 0) ++count;
        }
        return count;
    }
};
""",
            trace=r"""
function run(a) {
  let count = 0;
  a.forEach((x, i) => { const d = String(x).length, even = d % 2 === 0; if (even) count++; A.step(`${x} has ${d} digit${d > 1 ? 's' : ''}: ${even ? 'even' : 'odd'}. Count ${count}.`, A.arr('nums', a, { hl: { [i]: even ? 'ok' : 'dim' } })); });
  A.step(`${count} numbers have an even number of digits.`, A.text('Result', count, 'ok'));
}
A.scenario('Classic', 'nums = [12,345,2,6,7896]', () => run([12, 345, 2, 6, 7896]));
""",
        ),
    ],
)
