"""2108. Find First Palindromic String in the Array"""

PROBLEM = dict(
    num=2108,
    slug='find-first-palindromic-string-in-the-array',
    title='Find First Palindromic String in the Array',
    diff='Easy',
    topic='Two Pointers',
    spec=r"""
Return the first string in `words` that is a palindrome, or `""` if there is none.

**Example**
```
["abc","car","ada","racecar","cool"] → "ada"
["notapalindrome","racecar"]         → "racecar"
["def","ghi"]                        → ""
```

**Constraints**
* `1 <= words.length <= 100`, `1 <= words[i].length <= 100`
""",
    test=r"""
static FirstPalindrome solution;

TEST(examples) {
    expectEqual("ada", solution.firstPalindrome({"abc", "car", "ada", "racecar", "cool"}));
    expectEqual("racecar", solution.firstPalindrome({"notapalindrome", "racecar"}));
    expectEqual("", solution.firstPalindrome({"def", "ghi"}));
    expectEqual("a", solution.firstPalindrome({"ab", "a"}));
}
""",
    versions=[
        dict(
            name='Compare with the reversed word',
            idea='Turn each word around and test whether it is the same.',
            approach=r"""
**Library functions.** This is short, but always reverses the whole word, even if the first and the last letter are different already.

* Time: **O(L)** — for `L` letters in all words.
* Space: **O(w)** — a copy of the longest word with `w` letters.
""",
            code=r"""
class FirstPalindrome {
public:
    std::string firstPalindrome(const std::vector<std::string>& words) {
        for (const std::string& word : words)
            if (std::string(word.rbegin(), word.rend()) == word) return word;
        return "";
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(W) {
  A.step('Test the words in order.', A.arr('words', W)); for (let i = 0; i < W.length; i++) { const r = [...W[i]].reverse().join(''), o = r === W[i]; A.step(o ? `${W[i]} is the same in reverse.` : `${W[i]} becomes ${r}.`, A.arr('words', W, { hl: { [i]: o ? 'ok' : 'bad' } }), A.chars('word', W[i]), A.chars('reversed', r)); if (o) { A.step(`"${r}".`, A.text('Result', `"${r}"`, 'ok')); return; } } A.step('No word is a palindrome.', A.text('Result', '""', 'bad'));
}
A.scenario('Third word', 'abc, car, ada, racecar, cool', () => run(['abc', 'car', 'ada', 'racecar', 'cool']));
A.scenario('No palindrome', 'def, ghi', () => run(['def', 'ghi']));
""",
        ),
        dict(
            name='Two-pointer check per word',
            idea='Check each word with two pointers moving inward; return the first that passes.',
            approach=r"""
**Scan.** For each word, compare characters from both ends moving inward; stop at the first mismatch. Return the first word with none.

* Time: **O(total length)** — each letter is compared at most once.
* Space: **O(1)**.
""",
            code=r"""
class FirstPalindrome {
public:
    std::string firstPalindrome(const std::vector<std::string>& words) {
        for (const std::string& w : words)
            if (isPalindrome(w)) return w;
        return "";
    }

private:
    bool isPalindrome(const std::string& w) {
        for (int i = 0, j = std::ssize(w) - 1; i < j; ++i, --j)
            if (w[i] != w[j]) return false;
        return true;
    }
};
""",
            trace=r"""
function run(words) {
  A.step('Check the words in order.', A.arr('words', words));
  for (let k = 0; k < words.length; k++) {
    const w = words[k]; let i = 0, j = w.length - 1;
    while (i < j && w[i] === w[j]) { i++; j--; }
    const ok = i >= j;
    A.step(ok ? `"${w}" reads the same both ways.` : `"${w}": '${w[i]}' ≠ '${w[j]}'. Not a palindrome.`, A.arr('words', words, { hl: { [k]: ok ? 'ok' : 'bad' } }), A.chars(w, w, { hl: ok ? {} : { [i]: 'bad', [j]: 'bad' } }));
    if (ok) { A.step(`The first palindrome is "${w}".`, A.text('Result', w, 'ok')); return; }
  }
  A.step('No palindrome found.', A.text('Result', '""', 'bad'));
}
A.scenario('Example', '["abc","car","ada","racecar","cool"]', () => run(['abc', 'car', 'ada', 'racecar', 'cool']));
""",
        ),
    ],
)
