"""3136. Valid Word"""

PROBLEM = dict(
    num=3136,
    slug='valid-word',
    title='Valid Word',
    diff='Easy',
    topic='Strings',
    spec=r"""
A word is valid if it has at least 3 characters, contains only letters and digits, and has at least one vowel and at least one consonant (upper or lower case).

**Example**
```
"234Adas" → true
"b3"      → false
"a3$e"    → false
```

**Constraints**
* `1 <= word.length <= 20`, letters, digits, `@`, `#`, `$`
""",
    test=r"""
static ValidWord solution;

TEST(examples) {
    expectTrue(solution.isValid("234Adas"));
    expectFalse(solution.isValid("b3"));
    expectFalse(solution.isValid("a3$e"));
    expectFalse(solution.isValid("aei"));
    expectFalse(solution.isValid("123"));
    expectTrue(solution.isValid("UuE6b"));
}
""",
    versions=[
        dict(
            name='One check per rule',
            idea='Test every rule on its own with a standard algorithm.',
            approach=r"""
**One pass per rule.** `std::all_of` tests that every character is a letter or digit, `std::any_of` looks for a vowel and once more for a letter that is no vowel.

* Time: **O(n)** — at most three passes.
* Space: **O(1)**
""",
            code=r"""
class ValidWord {
public:
    bool isValid(const std::string& word) {
        auto isLetterOrDigit = [](char c) { return std::isalnum(c) != 0; };
        auto isVowel = [](char c) { return std::string("aeiouAEIOU").find(c) != std::string::npos; };
        auto isConsonant = [&](char c) { return std::isalpha(c) && !isVowel(c); };
        return word.size() >= 3 && std::all_of(word.begin(), word.end(), isLetterOrDigit) &&
               std::any_of(word.begin(), word.end(), isVowel) && std::any_of(word.begin(), word.end(), isConsonant);
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(w) {
  const R = [['at least three letters or digits', /^[a-z0-9]{3,}$/i], ['a vowel', /[aeiou]/i], ['a consonant', /[b-df-hj-np-tv-z]/i]]; A.step('Test three patterns.', A.chars('word', w)); let ok = true; R.forEach(([n, r]) => { const m = r.exec(w); ok = ok && !!m; A.step(`${m ? 'Found' : 'Missing'}: ${n}.`, A.chars('word', w, { hl: m ? Object.fromEntries([...m[0]].map((_, k) => [m.index + k, 'ok'])) : {} }), A.text('rule', n, m ? 'ok' : 'bad')); }); A.step(ok ? 'All rules hold: valid.' : 'Not valid.', A.text('Result', ok, ok ? 'ok' : 'bad'));
}
A.scenario('Valid', '"234Adas"', () => run('234Adas'));
A.scenario('Only vowels', '"aei"', () => run('aei'));
""",
        ),
        dict(
            name='One pass with flags',
            idea='Check each character once and remember whether a vowel and a consonant were seen.',
            approach=r"""
**Flags.** Reject short words. For each character: a digit is fine, a letter sets one of the two flags, anything else makes the word invalid.

* Time: **O(n)** — one pass.
* Space: **O(1)**
""",
            code=r"""
class ValidWord {
public:
    bool isValid(const std::string& word) {
        if (std::ssize(word) < 3) return false;
        bool vowel = false, consonant = false;
        for (char c : word) {
            if (static_cast<int>(std::string("aeiouAEIOU").find(c)) >= 0) vowel = true;
            else if (std::isalpha(c)) consonant = true;
            else if (!std::isdigit(c)) return false;
        }
        return vowel && consonant;
    }
};
""",
            trace=r"""
function run(w) {
  let v = false, c = false; A.step(`"${w}" has ${w.length} characters: ${w.length < 3 ? 'too short' : 'long enough'}.`, A.chars('word', w)); if (w.length < 3) { A.step('No other rule needs to be checked.', A.chars('word', w)); A.step('At least three characters are required.', A.vars({ length: w.length })); A.step('Not valid.', A.text('Result', 'false', 'bad')); return; } for (let i = 0; i < w.length; i++) { const x = w[i]; let s = 'a digit', ok = true; if (/[aeiou]/i.test(x)) { v = true; s = 'a vowel'; } else if (/[a-z]/i.test(x)) { c = true; s = 'a consonant'; } else if (!/\d/.test(x)) { s = 'not allowed'; ok = false; } A.step(`'${x}' is ${s}.`, A.chars('word', w, { hl: { [i]: ok ? 'ok' : 'bad' } }), A.vars({ vowel: v, consonant: c })); if (!ok) { A.step('Not valid.', A.text('Result', 'false', 'bad')); return; } } A.step(v && c ? 'Vowel and consonant found: valid.' : `No ${v ? 'consonant' : 'vowel'}: not valid.`, A.text('Result', v && c, v && c ? 'ok' : 'bad'));
}
A.scenario('Valid', '"234Adas"', () => run('234Adas'));
A.scenario('Forbidden character', '"a3$e"', () => run('a3$e'));
A.scenario('Too short', '"b3"', () => run('b3'));
""",
        ),
    ],
)
