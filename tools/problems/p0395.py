"""395. Longest Substring with At Least K Repeating Characters"""

PROBLEM = dict(
    num=395,
    slug='longest-substring-with-at-least-k-repeating-characters',
    title='Longest Substring with At Least K Repeating Characters',
    diff='Medium',
    topic='Sliding Window',
    spec=r"""
Return the length of the longest substring of `s` in which **every** character appears at least `k` times.

**Example**
```
s = "aaabb",  k = 3 → 3   ("aaa")
s = "ababbc", k = 2 → 5   ("ababb")
```

**Constraints**
* `1 <= s.length <= 10^4`, lower-case letters, `1 <= k <= 10^5`
""",
    test=r"""
static LongestSubstringKRepeating solution;

static void longest(const std::string& s, int k, int expected) {
    expectEqual(expected, solution.longestSubstring(s, k));
}

TEST(longestTable) {
    longest("aaabb", 3, 3);
    longest("ababbc", 2, 5);
    longest("a", 2, 0);
    longest("a", 1, 1);
    longest("bbaaacbd", 3, 3);
    longest("ababacb", 3, 0);
    longest("aaabbbcdd", 3, 6);
}
""",
    versions=[
        dict(
            name='Divide and conquer on rare letters',
            idea='A letter that appears fewer than k times can never be inside the answer, so split around it.',
            approach=r"""
**Split.** Count the letters of the current range. If every letter appears at least `k` times, the whole range is valid. Otherwise any
letter with a count below `k` is a wall: solve each piece between walls recursively and keep the best.

* Time: **O(26 · n)** — each level of recursion removes at least one distinct letter, so there are at most 26 levels of linear work.
* Space: **O(26)** — the recursion depth (plus a counter array per level).
""",
            code=r"""
class LongestSubstringKRepeating {
public:
    int longestSubstring(const std::string& s, int k) { return solve(s, 0, static_cast<int>(s.size()), k); }

private:
    int solve(const std::string& s, int lo, int hi, int k) {
        if (hi - lo < k) return 0;
        std::vector<int> count(26);
        for (int i = lo; i < hi; ++i) ++count[s[i] - 'a'];
        int best = 0, start = lo;
        bool split = false;
        for (int i = lo; i < hi; ++i) {
            if (count[s[i] - 'a'] < k) {
                split = true;
                best = std::max(best, solve(s, start, i, k));
                start = i + 1;
            }
        }
        if (!split) return hi - lo;
        return std::max(best, solve(s, start, hi, k));
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(s, k) {
  A.step(`Letters that appear fewer than ${k} times in a range can never be part of the answer. Split around them.`, A.chars('s', s));
  let best = 0;
  (function solve(lo, hi) {
    if (hi - lo < k) return;
    const cnt = {}; for (let i = lo; i < hi; i++) cnt[s[i]] = (cnt[s[i]] || 0) + 1;
    const walls = []; for (let i = lo; i < hi; i++) if (cnt[s[i]] < k) walls.push(i);
    if (!walls.length) { best = Math.max(best, hi - lo); A.step(`"${s.slice(lo, hi)}": every letter appears at least ${k} times. Valid, length ${hi - lo}.`, A.chars('s', s, { range: [lo, hi - 1] }), A.vars({ best })); return; }
    A.step(`"${s.slice(lo, hi)}": ${[...new Set(walls.map(i => s[i]))].join(', ')} appear${walls.length === 1 ? 's' : ''} too rarely. Split there.`, A.chars('s', s, { range: [lo, hi - 1], hl: Object.fromEntries(walls.map(i => [i, 'bad'])) }));
    let start = lo; walls.forEach(w => { solve(start, w); start = w + 1; }); solve(start, hi);
  })(0, s.length);
  A.step(`Longest valid piece: ${best}.`, A.text('Result', best, best ? 'ok' : 'bad'));
}
A.scenario('Two letters', '"ababbc", k = 2', () => run('ababbc', 2));
""",
        ),
        dict(
            name='Sliding window per distinct count',
            idea='Fix how many distinct letters the window may hold (1..26); for each, a plain sliding window works.',
            approach=r"""
**Add a constraint.** A plain window fails because adding a letter can make things worse or better. Fixing `target` = the number of
distinct letters allowed makes it monotone: grow the right end; shrink from the left while more than `target` distinct letters are in
the window. When the window has exactly `target` distinct letters and all of them reach `k`, it is a candidate. Try `target = 1..26`.

* Time: **O(26 · n)** — 26 linear sweeps.
* Space: **O(1)** — 26 counters.
""",
            code=r"""
class LongestSubstringKRepeating {
public:
    int longestSubstring(const std::string& s, int k) {
        int best = 0, n = std::ssize(s);
        for (int target = 1; target <= 26; ++target) {
            std::vector<int> count(26);
            int distinct = 0, atLeastK = 0;
            for (int lo = 0, hi = 0; hi < n; ++hi) {
                int c = s[hi] - 'a';
                if (count[c]++ == 0) ++distinct;
                if (count[c] == k) ++atLeastK;
                while (distinct > target) {
                    int d = s[lo++] - 'a';
                    if (count[d]-- == k) --atLeastK;
                    if (count[d] == 0) --distinct;
                }
                if (distinct == target && atLeastK == target) best = std::max(best, hi - lo + 1);
            }
        }
        return best;
    }
};
""",
            trace=r"""
function run(s, k) {
  let best = 0, bestRange = null;
  const distinctTotal = new Set(s).size;
  A.step(`For each target number of distinct letters (1..${distinctTotal} here), slide a window holding at most that many.`, A.chars('s', s), A.vars({ k }));
  for (let target = 1; target <= distinctTotal; target++) {
    const cnt = {}; let lo = 0, distinct = 0, atK = 0, found = null;
    for (let hi = 0; hi < s.length; hi++) {
      const c = s[hi]; if (!cnt[c]) distinct++; cnt[c] = (cnt[c] || 0) + 1; if (cnt[c] === k) atK++;
      while (distinct > target) { const d = s[lo++]; if (cnt[d] === k) atK--; cnt[d]--; if (!cnt[d]) distinct--; }
      if (distinct === target && atK === target && hi - lo + 1 > (found ? found[1] - found[0] + 1 : 0)) found = [lo, hi];
    }
    if (found && found[1] - found[0] + 1 > best) { best = found[1] - found[0] + 1; bestRange = found; }
    A.step(found ? `target = ${target}: the longest valid window is "${s.slice(found[0], found[1] + 1)}" (length ${found[1] - found[0] + 1}).` : `target = ${target}: no window has ${target} letters that all reach ${k}.`, A.chars('s', s, found ? { range: found } : {}), A.vars({ target, best }));
  }
  A.step(best ? `Longest: "${s.slice(bestRange[0], bestRange[1] + 1)}", length ${best}.` : 'No substring qualifies.', A.text('Result', best, best ? 'ok' : 'bad'));
}
A.scenario('Two letters', '"ababbc", k = 2', () => run('ababbc', 2));
A.scenario('One letter', '"aaabb", k = 3', () => run('aaabb', 3));
""",
        ),
    ],
)
