"""17. Letter Combinations of a Phone Number"""

PROBLEM = dict(
    num=17,
    slug='letter-combinations-of-a-phone-number',
    title='Letter Combinations of a Phone Number',
    diff='Medium',
    topic='Backtracking',
    spec=r"""
Given a string of digits `2-9`, return all letter combinations the number could represent on a phone keypad
(`2 = abc, 3 = def, 4 = ghi, 5 = jkl, 6 = mno, 7 = pqrs, 8 = tuv, 9 = wxyz`), in any order. An empty input gives an empty list.

**Example**
```
Input:  digits = "23"
Output: ["ad","ae","af","bd","be","bf","cd","ce","cf"]
```

**Constraints**
* `0 <= digits.length <= 4`
""",
    test=r"""
static LetterCombinations solution;

TEST(twoDigits) {
    expectEqual({"ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"}, solution.letterCombinations("23"));
}

TEST(empty) { expectEqual({}, solution.letterCombinations("")); }

TEST(fourLetterKey) { expectEqual({"p", "q", "r", "s"}, solution.letterCombinations("7")); }
""",
    versions=[
        dict(
            name='Iterative expansion',
            idea='Start with [""]; for each digit, extend every partial string with every letter of that digit.',
            approach=r"""
**Breadth-first build.** Keep a list of partial strings; for each digit, replace the list by every partial string extended with
each of its letters.

* Time: **O(4ⁿ · n)** — the final list has up to 4ⁿ strings of length n.
* Space: **O(4ⁿ · n)** — the intermediate lists.
""",
            code=r"""
class LetterCombinations {
    inline static const std::vector<std::string> KEYS = {"",    "",    "abc",  "def", "ghi",
                                                         "jkl", "mno", "pqrs", "tuv", "wxyz"};

public:
    std::vector<std::string> letterCombinations(const std::string& digits) {
        if (digits.empty()) return {};
        std::vector<std::string> partial = {""};
        for (char d : digits) {
            std::vector<std::string> next;
            for (const std::string& p : partial) {
                for (char c : KEYS[d - '0']) next.push_back(p + c);
            }
            partial = std::move(next);
        }
        return partial;
    }
};
""",
            tc='exp',
            sc='exp',
            trace=r"""
const KEYS = { 2: 'abc', 3: 'def', 4: 'ghi', 5: 'jkl', 6: 'mno', 7: 'pqrs', 8: 'tuv', 9: 'wxyz' };
function run(digits) {
  let partial = [''];
  A.step('Start with one empty string.', A.arr('partial', ['""']));
  for (const d of digits) { partial = partial.flatMap(p => [...KEYS[d]].map(c => p + c)); A.step(`Digit ${d} (${KEYS[d]}): extend every partial string with each letter.`, A.arr('partial', partial, { hl: partial.map((_, i) => [i, 'sel']) })); }
  A.step(`${partial.length} combinations.`, A.text('Result', JSON.stringify(partial), 'ok'));
}
A.scenario('Two digits', 'digits = "23"', () => run('23'));
""",
        ),
        dict(
            name='Backtracking',
            idea='Choose one letter per digit, depth by depth; each complete choice is one combination.',
            approach=r"""
**Backtracking.** At depth `i`, try each letter for `digits[i]`, append it, recurse to depth `i + 1`, then remove it. At depth
`digits.length` the builder holds a full combination.

* Time: **O(4ⁿ · n)** — up to 4 letters per digit, and each of the up to 4ⁿ results costs O(n) to copy.
* Space: **O(n)** — the recursion depth and builder (plus the output).
""",
            code=r"""
class LetterCombinations {
    inline static const std::vector<std::string> KEYS = {"",    "",    "abc",  "def", "ghi",
                                                         "jkl", "mno", "pqrs", "tuv", "wxyz"};

public:
    std::vector<std::string> letterCombinations(const std::string& digits) {
        std::vector<std::string> out;
        if (!digits.empty()) {
            std::string sb;
            backtrack(digits, 0, sb, out);
        }
        return out;
    }

private:
    void backtrack(const std::string& digits, int i, std::string& sb, std::vector<std::string>& out) {
        if (i == std::ssize(digits)) {
            out.push_back(sb);
            return;
        }
        for (char c : KEYS[digits[i] - '0']) {
            sb += c;
            backtrack(digits, i + 1, sb, out);
            sb.pop_back();
        }
    }
};
""",
            trace=r"""
const KEYS = { 2: 'abc', 3: 'def', 4: 'ghi', 5: 'jkl', 6: 'mno', 7: 'pqrs', 8: 'tuv', 9: 'wxyz' };
function run(digits) {
  const out = [], path = [];
  A.step(`Pick one letter for each digit. ${[...digits].map(d => `${d} → ${KEYS[d]}`).join(', ')}.`, A.chars('digits', digits), A.arr('combinations', out));
  (function bt(i) {
    if (i === digits.length) { out.push(path.join('')); A.step(`All digits have a letter: record "${path.join('')}".`, A.chars('digits', digits), A.stack('current path', path), A.arr('combinations', out, { hl: { [out.length - 1]: 'ok' } })); return; }
    for (const c of KEYS[digits[i]]) {
      path.push(c);
      A.step(`Digit ${digits[i]}: try '${c}'.`, A.chars('digits', digits, { hl: { [i]: 'cur' } }), A.stack('current path', path), A.arr('combinations', out));
      bt(i + 1);
      path.pop();
    }
  })(0);
  A.step(`${out.length} combinations in total.`, A.arr('combinations', out, { hl: out.map((_, k) => [k, 'ok']) }));
}
A.scenario('Two digits', 'digits = "23"', () => run('23'));
""",
        ),
    ],
)
