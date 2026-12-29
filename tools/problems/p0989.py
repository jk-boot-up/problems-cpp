"""989. Add to Array-Form of Integer"""

PROBLEM = dict(
    num=989,
    slug='add-to-array-form-of-integer',
    title='Add to Array-Form of Integer',
    diff='Easy',
    topic='Array',
    spec=r"""
`num` holds the digits of an integer from left to right. Return the digits of `num + k`.

**Example**
```
[1,2,0,0], k = 34 → [1,2,3,4]
[2,7,4], k = 181  → [4,5,5]
[2,1,5], k = 806  → [1,0,2,1]
```

**Constraints**
* up to `10^4` digits, `1 <= k <= 10^4`
""",
    test=r"""
static AddToArrayForm solution;

TEST(examples) {
    expectEqual({1, 2, 3, 4}, solution.addToArrayForm({1, 2, 0, 0}, 34));
    expectEqual({4, 5, 5}, solution.addToArrayForm({2, 7, 4}, 181));
    expectEqual({1, 0, 2, 1}, solution.addToArrayForm({2, 1, 5}, 806));
    expectEqual({1, 0, 0, 0, 0}, solution.addToArrayForm({0}, 10000));
}
""",
    versions=[
        dict(
            name='Add two digit lists',
            idea='Split k into digits as well and add two numbers in digit form.',
            approach=r"""
**Written addition.** C++ has no type for numbers of any length. Bring both numbers into the same form, a list of digits with the lowest first, and add them digit by digit with a carry.

* Time: **O(n)** — each digit once.
* Space: **O(n)** — the digits of both numbers.
""",
            code=r"""
class AddToArrayForm {
public:
    std::vector<int> addToArrayForm(const std::vector<int>& num, int k) {
        std::vector<int> addend;  // the digits of k, lowest first
        for (; k > 0; k /= 10) addend.push_back(k % 10);
        std::vector<int> digits(num.rbegin(), num.rend());  // lowest first as well
        digits.resize(std::max(digits.size(), addend.size()));
        int carry = 0;
        for (int i = 0; i < std::ssize(digits); ++i) {
            int sum = digits[i] + (i < std::ssize(addend) ? addend[i] : 0) + carry;
            digits[i] = sum % 10;
            carry = sum / 10;
        }
        if (carry > 0) digits.push_back(carry);
        return {digits.rbegin(), digits.rend()};
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, k) {
  const t = a.join(''), s = String(BigInt(t) + BigInt(k)); A.step('Join the digits to a text.', A.arr('num', a)); A.step(`"${t}" becomes a large integer.`, A.vars({ num: t })); A.step(`${t} + ${k} = ${s}.`, A.vars({ num: t, k, sum: s })); A.step('Split the sum into digits.', A.chars('sum', s)); A.step('Done.', A.arr('Result', [...s].map(Number)));
}
A.scenario('One digit more', 'k = 806', () => run([2, 1, 5], 806));
""",
        ),
        dict(
            name='The number is the carry',
            idea='Add the whole number k at the last digit and carry the rest to the left.',
            approach=r"""
**One variable.** `k` itself is used as the carry: add the current digit to `k`, write `k % 10` and keep `k / 10`. The loop ends when both the digits and the carry are used up. The digits come out from right to left, so reverse the list at the end.

* Time: **O(n + log k)** — one step per digit.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class AddToArrayForm {
public:
    std::vector<int> addToArrayForm(const std::vector<int>& num, int k) {
        std::vector<int> out;
        for (int i = std::ssize(num) - 1; i >= 0 || k > 0; --i) {
            if (i >= 0) k += num[i];
            out.push_back(k % 10);
            k /= 10;
        }
        std::reverse(out.begin(), out.end());
        return out;
    }
};
""",
            trace=r"""
function run(a, k) {
  const O = []; A.step(`Add ${k} at the last digit.`, A.arr('num', a), A.vars({ k })); for (let i = a.length - 1; i >= 0 || k > 0; i--) { const s = k + (i >= 0 ? a[i] : 0); O.unshift(s % 10); A.step(i >= 0 ? `${a[i]} + ${k} = ${s}: write ${s % 10}, carry ${Math.floor(s / 10)}.` : `No digit left, only the carry ${k}: write ${s % 10}.`, A.arr('num', a, { hl: { [i]: 'cur' } }), A.arr('result', O, { noIdx: true, hl: { 0: 'ok' } }), A.vars({ k: Math.floor(s / 10) })); k = Math.floor(s / 10); } A.step(`${O.join('')}.`, A.arr('Result', O));
}
A.scenario('Same length', 'k = 34', () => run([1, 2, 0, 0], 34));
A.scenario('One digit more', 'k = 806', () => run([2, 1, 5], 806));
""",
        ),
    ],
)
