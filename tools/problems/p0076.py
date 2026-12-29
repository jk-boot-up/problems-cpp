"""76. Minimum Window Substring"""

PROBLEM = dict(
    num=76,
    slug='minimum-window-substring',
    title='Minimum Window Substring',
    diff='Hard',
    topic='Sliding Window',
    spec=r"""
Given strings `s` and `t`, return the **shortest substring** of `s` that contains every character of `t` (including duplicates).
Return `""` if there is none. The answer is unique when it exists.

**Example 1**
```
Input:  s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"
```

**Example 2**
```
Input:  s = "a", t = "a"
Output: "a"
```

**Example 3**
```
Input:  s = "a", t = "aa"
Output: ""
```

**Constraints**
* `1 <= s.length, t.length <= 10^5`; upper- and lower-case letters.
""",
    test=r"""
static MinimumWindowSubstring solution;

static void finds(const std::string& s, const std::string& t, const std::string& expected) {
    expectEqual(expected, solution.minWindow(s, t));
}

TEST(findsTable) {
    finds("ADOBECODEBANC", "ABC", "BANC");
    finds("a", "a", "a");
    finds("a", "aa", "");
    finds("ab", "b", "b");
    finds("aaflslflsldkalskaaa", "aaa", "aaa");
}
""",
    versions=[
        dict(
            name='Extend from each start',
            idea='For every start, go right until all letters are found.',
            approach=r"""
**Brute force.** Count down the needed letters from each start index. As soon as nothing is missing, this is the shortest window for this start.

* Time: **O(m²)** — up to `m` steps for each of the `m` starts, `m` is the length of `s`.
* Space: **O(1)** — 128 counters.
""",
            code=r"""
class MinimumWindowSubstring {
public:
    std::string minWindow(const std::string& s, const std::string& t) {
        std::string best = "";
        for (int start = 0; start < std::ssize(s); ++start) {
            std::vector<int> need(128);
            for (char c : t) ++need[c];
            int missing = std::ssize(t);
            for (int end = start; end < std::ssize(s); ++end) {
                if (need[s[end]]-- > 0) --missing;
                if (missing > 0) continue;
                if (best.empty() || end - start + 1 < std::ssize(best)) best = s.substr(start, end + 1 - start);
                break;
            }
        }
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s, t) {
  let b = ''; A.step(`Search a window with ${[...t].join(', ')}.`, A.chars('s', s)); for (let i = 0; i < s.length; i++) { const N = [...t]; let j = i; for (; j < s.length; j++) { const k = N.indexOf(s[j]); if (k >= 0) N.splice(k, 1); if (!N.length) break; } const o = j < s.length; if (o && (!b || j - i + 1 < b.length)) b = s.slice(i, j + 1); A.step(o ? `From ${i}: complete at ${j}, length ${j - i + 1}.` : `From ${i}: ${N.join(', ')} missing at the end.`, A.chars('s', s, { range: [i, Math.min(j, s.length - 1)], hl: { [i]: 'cur', [j]: 'ok' } }), A.text('best', b || '(none)')); } A.step(b ? `Shortest window: ${b}.` : 'There is no window.', A.text('Result', `"${b}"`, b ? 'ok' : 'bad'));
}
A.scenario('Several windows', 's = "ADOBECODEBANC", t = "ABC"', () => run('ADOBECODEBANC', 'ABC'));
A.scenario('Letter needed twice', 's = "abca", t = "aa"', () => run('abca', 'aa'));
""",
        ),
        dict(
            name='Sliding window with counts',
            idea='Expand right until the window covers t, then shrink left as far as it stays covering; remember the smallest.',
            approach=r"""
**Sliding window.** `need[c]` counts what `t` still needs; `missing` is how many characters are still missing.
Move `right`: if `need[s[right]] > 0`, it fills a gap (`missing--`); decrement `need` either way. When `missing == 0`, shrink from
the left while `need[s[left]] < 0` (that character is in surplus), record the window, then give up `s[left]` to keep searching.

* Time: **O(m + n)** — each pointer passes over s once, plus one pass over t.
* Space: **O(1)** — a fixed 128-entry count array.
""",
            code=r"""
class MinimumWindowSubstring {
public:
    std::string minWindow(const std::string& s, const std::string& t) {
        std::vector<int> need(128);
        for (char c : t) ++need[c];
        int missing = std::ssize(t), left = 0, bestStart = 0, bestLen = INT_MAX;
        for (int right = 0; right < std::ssize(s); ++right) {
            if (need[s[right]]-- > 0) --missing;
            while (missing == 0) {
                if (right - left + 1 < bestLen) {
                    bestLen = right - left + 1;
                    bestStart = left;
                }
                if (++need[s[left++]] > 0) ++missing;
            }
        }
        return bestLen == INT_MAX ? "" : s.substr(bestStart, bestLen);
    }
};
""",
            trace=r"""
function run(s, t) {
  const need = new Map(); for (const c of t) need.set(c, (need.get(c) || 0) + 1);
  let missing = t.length, left = 0, bs = 0, bl = Infinity;
  const needView = () => new Map([...need].filter(([c]) => t.includes(c)));
  A.step(`We need the characters of "${t}". Expand right until nothing is missing, then shrink left.`, A.chars('s', s), A.map('still needed', needView()), A.vars({ missing }));
  for (let r = 0; r < s.length; r++) {
    const c = s[r], useful = (need.get(c) || 0) > 0;
    need.set(c, (need.get(c) || 0) - 1); if (useful) missing--;
    A.step(useful ? `'${c}' fills a gap. ${missing} character${missing === 1 ? '' : 's'} still missing.` : `'${c}' is not needed right now.`, A.chars('s', s, { range: [left, r], hl: { [r]: useful ? 'ok' : 'cur' } }), A.map('still needed', needView()), A.vars({ missing, best: bl === Infinity ? '-' : s.substr(bs, bl) }));
    while (missing === 0) {
      if (r - left + 1 < bl) { bl = r - left + 1; bs = left; A.step(`The window "${s.slice(left, r + 1)}" covers t. It is the smallest so far.`, A.chars('s', s, { range: [left, r], hl: [...Array(r - left + 1).keys()].map(x => [left + x, 'sel']) }), A.vars({ missing, best: s.substr(bs, bl) })); }
      const d = s[left]; need.set(d, need.get(d) + 1);
      if (need.get(d) > 0) { missing++; A.step(`Removing '${d}' from the left breaks the cover. Go back to expanding.`, A.chars('s', s, { range: [left, r], hl: { [left]: 'bad' } }), A.map('still needed', needView()), A.vars({ missing })); }
      left++;
    }
  }
  const res = bl === Infinity ? '' : s.substr(bs, bl);
  A.step(res ? `The minimum window is "${res}".` : 'No window covers t, so the answer is "".', A.chars('s', s, res ? { range: [bs, bs + bl - 1] } : {}), A.text('Result', `"${res}"`, res ? 'ok' : 'bad'));
}
A.scenario('Classic', 's = "ADOBECODEBANC", t = "ABC"', () => run('ADOBECODEBANC', 'ABC'));
A.scenario('Edge: impossible', 's = "ab", t = "aa"', () => run('ab', 'aa'));
""",
        ),
    ],
)
