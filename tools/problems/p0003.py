"""3. Longest Substring Without Repeating Characters"""

PROBLEM = dict(
    num=3,
    slug='longest-substring-without-repeating-characters',
    title='Longest Substring Without Repeating Characters',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Given a string `s`, return the length of the longest **substring** (contiguous) that contains no repeated characters.

**Example 1**
```
Input:  s = "abcabcbb"
Output: 3   ("abc")
```

**Example 2**
```
Input:  s = "bbbbb"
Output: 1
```

**Example 3**
```
Input:  s = "pwwkew"
Output: 3   ("wke"; "pwke" is a subsequence, not a substring)
```

**Constraints**
* `0 <= s.length <= 5 * 10^4`; letters, digits, symbols and spaces.
""",
    test=r"""
static LongestSubstring solution;

static void finds(const std::string& s, int expected) { expectEqual(expected, solution.lengthOfLongestSubstring(s)); }

TEST(findsTable) {
    finds("abcabcbb", 3);
    finds("bbbbb", 1);
    finds("pwwkew", 3);
    finds("abba", 2);
    finds("dvdf", 3);
}

TEST(empty) { expectEqual(0, solution.lengthOfLongestSubstring("")); }
""",
    versions=[
        dict(
            name='Window with a hash set',
            idea='Grow the window on the right; while the new character is already inside, shrink from the left.',
            approach=r"""
**Sliding window with a set.** The set holds the window's characters. Before adding `s[right]`, remove `s[left]` and advance
`left` until `s[right]` is no longer in the set.

* Time: **O(n)** — each character is added once and removed at most once.
* Space: **O(k)** — the set holds at most k distinct characters.
""",
            code=r"""
class LongestSubstring {
public:
    int lengthOfLongestSubstring(const std::string& s) {
        MyHashSet<char> window;
        int left = 0, best = 0;
        for (int right = 0; right < std::ssize(s); ++right) {
            char c = s[right];
            while (window.contains(c)) {
                window.erase(s[left++]);
            }
            window.insert(c);
            best = std::max(best, right - left + 1);
        }
        return best;
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s) {
  const win = new Set();
  let left = 0, best = 0;
  A.step('The set holds the characters inside the window.', A.chars('s', s), A.hashTable('window set', win), A.vars({ best }));
  for (let r = 0; r < s.length; r++) {
    while (win.has(s[r])) { A.step(`'${s[r]}' is already in the window. Remove '${s[left]}' from the left.`, A.chars('s', s, { range: [left, r - 1], hl: { [left]: 'bad', [r]: 'cur' } }), A.hashTable('window set', win)); win.delete(s[left++]); }
    win.add(s[r]); best = Math.max(best, r - left + 1);
    A.step(`Add '${s[r]}'. Window "${s.slice(left, r + 1)}", best ${best}.`, A.chars('s', s, { range: [left, r], hl: { [r]: 'ok' } }), A.hashTable('window set', win), A.vars({ best }));
  }
  A.step(`Longest length: ${best}. Characters may be removed one by one, but each only once.`, A.text('Result', best, 'ok'));
}
A.scenario('Classic', 's = "abcabcbb"', () => run('abcabcbb'));
""",
        ),
        dict(
            name='Window with last-seen index',
            idea='Keep a window with no repeats; when a character repeats, jump the left edge just past its previous position.',
            approach=r"""
**Sliding window with last positions.** Store the last index of every character. Move `right` across the string; if `s[right]`
was last seen at or after `left`, jump `left` to one past that position. The window `left..right` never contains a repeat.

* Time: **O(n)** — each character is processed once; left only jumps forward.
* Space: **O(k)** — k is the alphabet size (here a fixed array of 128 entries).
""",
            code=r"""
class LongestSubstring {
public:
    int lengthOfLongestSubstring(const std::string& s) {
        std::vector<int> last(128, -1);
        int left = 0, best = 0;
        for (int right = 0; right < std::ssize(s); ++right) {
            char c = s[right];
            if (last[c] >= left) {
                left = last[c] + 1;
            }
            last[c] = right;
            best = std::max(best, right - left + 1);
        }
        return best;
    }
};
""",
            trace=r"""
function run(s) {
  const last = new Map();
  let left = 0, best = 0, bl = 0;
  A.step('Move the right edge one character at a time. Remember where each character was last seen.', A.chars('s', s), A.map('last seen', last), A.vars({ left, best }));
  for (let r = 0; r < s.length; r++) {
    const c = s[r];
    if (last.has(c) && last.get(c) >= left) {
      const old = left; left = last.get(c) + 1;
      A.step(`'${c}' was last seen at ${last.get(c)}, inside the window. Jump left from ${old} to ${left}.`, A.chars('s', s, { range: [old, r], ptr: [[left, 'L'], [r, 'R']], hl: { [last.get(c)]: 'bad', [r]: 'bad' } }), A.map('last seen', last), A.vars({ left, best }));
    }
    last.set(c, r);
    if (r - left + 1 > best) { best = r - left + 1; bl = left; }
    A.step(`Window "${s.slice(left, r + 1)}" has length ${r - left + 1}. Best so far: ${best}.`, A.chars('s', s, { range: [left, r], ptr: [[left, 'L'], [r, 'R']], hl: { [r]: 'cur' } }), A.map('last seen', last), A.vars({ left, best }));
  }
  A.step(`The longest substring without repeats is "${s.slice(bl, bl + best)}", length ${best}.`, A.chars('s', s, { range: [bl, bl + best - 1] }), A.text('Result', best, 'ok'));
}
A.scenario('Classic', 's = "abcabcbb"', () => run('abcabcbb'));
A.scenario('Jump left', 's = "pwwkew"', () => run('pwwkew'));
A.scenario('Edge: old repeat outside the window', 's = "abba"', () => run('abba'));
""",
        ),
    ],
)
