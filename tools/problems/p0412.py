"""412. Fizz Buzz"""

PROBLEM = dict(
    num=412,
    slug='fizz-buzz',
    title='Fizz Buzz',
    diff='Easy',
    topic='Math',
    spec=r"""
Return a list of `1..n` as strings where multiples of 3 are `"Fizz"`, multiples of 5 `"Buzz"`, multiples of both `"FizzBuzz"`.

**Example**
```
n = 5 → ["1","2","Fizz","4","Buzz"]
```

**Constraints**
* `1 <= n <= 10^4`
""",
    test=r"""
static FizzBuzz solution;

TEST(fifteen) {
    expectEqual({"1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz", "11", "Fizz", "13", "14", "FizzBuzz"},
                solution.fizzBuzz(15));
}
""",
    versions=[
        dict(
            name='Direct checks',
            idea='Check divisibility by 15 first, then by 3 and by 5.',
            approach=r"""
**Build the label.** Append `"Fizz"` if divisible by 3 and `"Buzz"` if divisible by 5; if nothing was appended, use the number.

* Time: **O(n)** — one pass.
* Space: **O(1)** — apart from the output.
""",
            code=r"""
class FizzBuzz {
public:
    std::vector<std::string> fizzBuzz(int n) {
        std::vector<std::string> out;
        for (int i = 1; i <= n; ++i) {
            std::string s = (i % 3 == 0 ? std::string("Fizz") : "") + (i % 5 == 0 ? std::string("Buzz") : "");
            out.push_back(s.empty() ? std::to_string(i) : s);
        }
        return out;
    }
};
""",
            trace=r"""
function run(n) {
  const out = [];
  for (let i = 1; i <= n; i++) { const s = (i % 3 ? '' : 'Fizz') + (i % 5 ? '' : 'Buzz') || String(i); out.push(s); A.step(`${i}: ${s === String(i) ? 'not divisible by 3 or 5' : `${i % 3 ? '' : 'divisible by 3'}${!(i % 3) && !(i % 5) ? ' and ' : ''}${i % 5 ? '' : 'divisible by 5'}`} → "${s}".`, A.arr('output', out, { hl: { [i - 1]: s === String(i) ? 'dim' : 'ok' }, noIdx: true })); }
}
A.scenario('n = 15', '1 to 15', () => run(15));
""",
        ),
        dict(
            name='Append the words',
            idea='Build the text from one rule per word instead of testing 15.',
            approach=r"""
**Rules as data.** Divisors and words stand in two arrays. For each number, append the word of every divisor that fits. If the text stays empty, use the number. A new rule such as 7 → `Jazz` needs only one more entry.

* Time: **O(n)** — two tests per number.
* Space: **O(1)** — besides the result.
""",
            code=r"""
class FizzBuzz {
    inline static const std::vector<int> DIVISORS = {3, 5};
    inline static const std::vector<std::string> WORDS = {"Fizz", "Buzz"};

public:
    std::vector<std::string> fizzBuzz(int n) {
        std::vector<std::string> out;
        for (int i = 1; i <= n; ++i) {
            std::string text;
            for (int k = 0; k < std::ssize(DIVISORS); ++k)
                if (i % DIVISORS[k] == 0) text += WORDS[k];
            out.push_back(text.empty() ? std::to_string(i) : text);
        }
        return out;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(n) {
  const D = [[3, 'Fizz'], [5, 'Buzz']], O = []; A.step('Each rule has a divisor and a word.', A.map('rules', Object.fromEntries(D))); for (let i = 1; i <= n; i++) { const F = D.filter(d => i % d[0] === 0); O.push(F.map(d => d[1]).join('') || String(i)); A.step(F.length ? `${i} is divisible by ${F.map(d => d[0]).join(' and ')}: ${O.at(-1)}.` : `No rule fits ${i}.`, A.arr('result', O, { noIdx: true, hl: { [i - 1]: F.length ? 'ok' : 'cur' } }), A.vars({ i })); } A.step('Done.', A.arr('Result', O, { noIdx: true }));
}
A.scenario('Up to the first FizzBuzz', 'n = 15', () => run(15));
""",
        ),
    ],
)
