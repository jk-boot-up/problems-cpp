"""438. Find All Anagrams in a String"""

PROBLEM = dict(
    num=438,
    slug='find-all-anagrams-in-a-string',
    title='Find All Anagrams in a String',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Return the start indices of all substrings of `s` that are anagrams of `p`, in any order.

**Example**
```
s = "cbaebabacd", p = "abc" → [0,6]
s = "abab", p = "ab"        → [0,1,2]
```

**Constraints**
* `1 <= s.length, p.length <= 3 * 10^4`; lowercase letters.
""",
    test=r"""
static FindAllAnagrams solution;

TEST(examples) {
    expectEqual({0, 6}, solution.findAnagrams("cbaebabacd", "abc"));
    expectEqual({0, 1, 2}, solution.findAnagrams("abab", "ab"));
    expectEqual({}, solution.findAnagrams("a", "ab"));
}
""",
    versions=[
        dict(
            name='Sort each part',
            idea='Compare the sorted letters of every part with the sorted pattern.',
            approach=r"""
**Brute force.** Two texts are anagrams if their sorted letters are equal. Cut out each part of the length of `p` and sort it. Neighbouring parts share almost all letters, but nothing is reused.

* Time: **O(n · m log m)** — `m` is the length of `p`.
* Space: **O(m)** — one part.
""",
            code=r"""
class FindAllAnagrams {
public:
    std::vector<int> findAnagrams(const std::string& s, const std::string& p) {
        std::string wanted = sorted(p);
        std::vector<int> out;
        for (int i = 0; i + std::ssize(p) <= std::ssize(s); ++i)
            if (sorted(s.substr(i, std::ssize(p))) == wanted) out.push_back(i);
        return out;
    }

private:
    std::string sorted(const std::string& text) {
        std::string letters = text;
        std::sort(letters.begin(), letters.end());
        return letters;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(s, p) {
  const m = p.length, w = [...p].sort().join(''), O = []; A.step(`Sorted pattern: ${w}.`, A.chars('s', s), A.text('sorted p', w)); for (let i = 0; i + m <= s.length; i++) { const q = s.slice(i, i + m), t = [...q].sort().join(''), o = t === w; if (o) O.push(i); A.step(`${q} sorted is ${t}${o ? ': an anagram' : ''}.`, A.chars('s', s, { range: [i, i + m - 1], hl: Object.fromEntries([...Array(m).keys()].map(k => [i + k, o ? 'ok' : 'bad'])) }), A.arr('found', O, { noIdx: true })); } A.step(`${O.length} anagram${O.length === 1 ? '' : 's'}.`, A.arr('Result', O, { noIdx: true }));
}
A.scenario('Two hits', '"cbaebabacd", "abc"', () => run('cbaebabacd', 'abc'));
A.scenario('Overlapping hits', '"abab", "ab"', () => run('abab', 'ab'));
""",
        ),
        dict(
            name='Fixed sliding window with counts',
            idea='Slide a window of length |p| and keep letter counts; a window is an anagram when every count matches.',
            approach=r"""
**Counts + mismatch counter.** `need[c]` is `count_p(c) - count_window(c)`; `diff` is the number of letters with `need != 0`. Adding or
removing a letter changes one count and updates `diff` in O(1). A window with `diff == 0` is an anagram.

* Time: **O(n)** — each letter enters and leaves the window once.
* Space: **O(1)** — 26 counters.
""",
            code=r"""
class FindAllAnagrams {
public:
    std::vector<int> findAnagrams(const std::string& s, const std::string& p) {
        std::vector<int> out;
        if (std::ssize(p) > std::ssize(s)) return out;
        std::vector<int> need(26);
        for (char c : p) ++need[c - 'a'];
        int diff = 0;
        for (int x : need)
            if (x != 0) ++diff;
        for (int i = 0; i < std::ssize(s); ++i) {
            diff += change(need, s[i] - 'a', -1);
            if (i >= std::ssize(p)) diff += change(need, s[i - std::ssize(p)] - 'a', 1);
            if (i >= std::ssize(p) - 1 && diff == 0) out.push_back(i - static_cast<int>(p.size()) + 1);
        }
        return out;
    }

private:
    /** Applies delta to need[c] and returns how the number of non-zero entries changed. */
    static int change(std::vector<int>& need, int c, int delta) {
        int before = need[c] != 0 ? 1 : 0;
        need[c] += delta;
        return (need[c] != 0 ? 1 : 0) - before;
    }
};
""",
            trace=r"""
function run(s, p) {
  const k = p.length, out = [], cnt = {}, need = {}; [...p].forEach(c => (need[c] = (need[c] || 0) + 1));
  A.step(`Slide a window of ${k} letters over s, comparing its letter counts with those of "${p}".`, A.chars('s', s), A.map('counts in p', need));
  for (let i = 0; i < s.length; i++) {
    cnt[s[i]] = (cnt[s[i]] || 0) + 1;
    if (i >= k) { cnt[s[i - k]]--; if (!cnt[s[i - k]]) delete cnt[s[i - k]]; }
    if (i >= k - 1) {
      const ok = Object.keys(need).every(c => need[c] === cnt[c]) && Object.keys(cnt).every(c => cnt[c] === need[c]);
      if (ok) out.push(i - k + 1);
      A.step(`Window "${s.slice(i - k + 1, i + 1)}" ${ok ? 'has the same counts: an anagram' : 'does not match'}.`, A.chars('s', s, { range: [i - k + 1, i], hl: ok ? Object.fromEntries([...Array(k)].map((_, t) => [i - k + 1 + t, 'ok'])) : {} }), A.map('window counts', cnt), A.arr('starts', out));
    }
  }
}
A.scenario('abc', 's = "cbaebabacd", p = "abc"', () => run('cbaebabacd', 'abc'));
""",
        ),
    ],
)
