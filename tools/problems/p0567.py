"""567. Permutation in String"""

PROBLEM = dict(
    num=567,
    slug='permutation-in-string',
    title='Permutation in String',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Return `true` if `s2` contains a permutation of `s1` as a substring.

**Example**
```
s1 = "ab", s2 = "eidbaooo" → true ("ba"),   s1 = "ab", s2 = "eidboaoo" → false
```

**Constraints**
* `1 <= s1.length, s2.length <= 10^4`; lowercase letters.
""",
    test=r"""
static PermutationInString solution;

static void checks(const std::string& s1, const std::string& s2, bool expected) {
    expectEqual(expected, solution.checkInclusion(s1, s2));
}

TEST(checksTable) {
    checks("ab", "eidbaooo", true);
    checks("ab", "eidboaoo", false);
    checks("adc", "dcda", true);
    checks("abc", "ab", false);
}
""",
    versions=[
        dict(
            name='Remove found letters',
            idea='For each start, strike out the letters of s1 one after the other.',
            approach=r"""
**Brute force.** Begin a new list of the wanted letters at every index of `s2`. Each following letter must still be in the list and is removed. If the list becomes empty, a permutation is found.

* Time: **O(n · m²)** — `m` is the length of `s1`; each removal searches the list.
* Space: **O(m)** — the list.
""",
            code=r"""
class PermutationInString {
public:
    bool checkInclusion(const std::string& s1, const std::string& s2) {
        for (int start = 0; start + std::ssize(s1) <= std::ssize(s2); ++start) {
            std::string rest = s1;
            for (int i = start; !rest.empty(); ++i) {
                int found = static_cast<int>(rest.find(s2.substr(i, 1)));
                if (found < 0) break;
                rest.erase(found, 1);
            }
            if (rest.empty()) return true;
        }
        return false;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(p, s) {
  A.step(`Search a permutation of ${p}.`, A.chars('s2', s)); for (let b = 0; b + p.length <= s.length; b++) { let r = [...p], i = b; while (r.length) { const k = r.indexOf(s[i]); if (k < 0) break; r.splice(k, 1); i++; } const o = !r.length; A.step(o ? `From ${b}: all letters are struck out.` : `From ${b}: ${s[i]} is not among the wanted letters ${r.join(', ')}.`, A.chars('s2', s, { range: [b, b + p.length - 1], hl: { ...Object.fromEntries([...Array(i - b).keys()].map(k => [b + k, 'ok'])), ...(o ? {} : { [i]: 'bad' }) } }), A.arr('still wanted', r, { noIdx: true })); if (o) { A.step('Contained.', A.text('Result', true, 'ok')); return; } } A.step('No start works.', A.text('Result', false, 'bad'));
}
A.scenario('Found', '"ab" in "eidbaooo"', () => run('ab', 'eidbaooo'));
A.scenario('Not found', '"ab" in "eidboaoo"', () => run('ab', 'eidboaoo'));
""",
        ),
        dict(
            name='Fixed window with counts',
            idea="Slide a window of length |s1| over s2; a permutation exists when the window's letter counts equal s1's.",
            approach=r"""
**Counts + matches.** Keep `need[26]` (s1 minus window) and `zero` = how many letters currently have `need == 0`. Each letter entering or
leaving the window updates one count and `zero` in O(1); `zero == 26` means the window is a permutation.

* Time: **O(n)** — n = |s2|.
* Space: **O(1)** — 26 counters.
""",
            code=r"""
class PermutationInString {
public:
    bool checkInclusion(const std::string& s1, const std::string& s2) {
        int k = std::ssize(s1);
        if (k > std::ssize(s2)) return false;
        std::vector<int> need(26);
        for (char c : s1) ++need[c - 'a'];
        int zero = 0;
        for (int x : need)
            if (x == 0) ++zero;
        for (int i = 0; i < std::ssize(s2); ++i) {
            zero += update(need, s2[i] - 'a', -1);
            if (i >= k) zero += update(need, s2[i - k] - 'a', 1);
            if (zero == 26) return true;
        }
        return false;
    }

private:
    /** Applies delta and returns the change in the number of zero entries. */
    static int update(std::vector<int>& need, int c, int delta) {
        int before = need[c] == 0 ? 1 : 0;
        need[c] += delta;
        return (need[c] == 0 ? 1 : 0) - before;
    }
};
""",
            trace=r"""
function run(s1, s2) {
  const k = s1.length, need = {}; [...s1].forEach(c => (need[c] = (need[c] || 0) + 1));
  const cnt = {};
  A.step(`Slide a window of ${k} letters over s2 and compare its letter counts with those of "${s1}".`, A.chars('s2', s2), A.map('counts in s1', need));
  for (let i = 0; i < s2.length; i++) {
    cnt[s2[i]] = (cnt[s2[i]] || 0) + 1;
    if (i >= k) { cnt[s2[i - k]]--; if (!cnt[s2[i - k]]) delete cnt[s2[i - k]]; }
    if (i >= k - 1) {
      const ok = Object.keys(need).every(c => need[c] === cnt[c]) && Object.keys(cnt).length === Object.keys(need).length;
      A.step(`Window "${s2.slice(i - k + 1, i + 1)}": ${ok ? 'same counts, so it is a permutation of s1.' : 'counts differ.'}`, A.chars('s2', s2, { range: [i - k + 1, i], hl: ok ? Object.fromEntries([...Array(k)].map((_, t) => [i - k + 1 + t, 'ok'])) : {} }), A.map('window counts', cnt));
      if (ok) { A.step('Found a permutation.', A.text('Result', 'true', 'ok')); return; }
    }
  }
  A.step('No window matched.', A.text('Result', 'false', 'bad'));
}
A.scenario('Found', 's1 = "ab", s2 = "eidbaooo"', () => run('ab', 'eidbaooo'));
""",
        ),
    ],
)
