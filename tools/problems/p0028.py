"""28. Find the Index of the First Occurrence in a String"""

PROBLEM = dict(
    num=28,
    slug='find-the-index-of-the-first-occurrence-in-a-string',
    title='Find the Index of the First Occurrence in a String',
    diff='Easy',
    topic='Array / String',
    spec=r"""
Return the index of the first occurrence of `needle` in `haystack`, or `-1` if `needle` does not occur.

**Example 1**
```
Input:  haystack = "sadbutsad", needle = "sad"
Output: 0
```

**Example 2**
```
Input:  haystack = "leetcode", needle = "leeto"
Output: -1
```

**Constraints**
* `1 <= haystack.length, needle.length <= 10^4`, lowercase letters only.
""",
    test=r"""
static StrStr solution;

static void finds(const std::string& haystack, const std::string& needle, int expected) {
    expectEqual(expected, solution.strStr(haystack, needle));
}

TEST(findsTable) {
    finds("sadbutsad", "sad", 0);
    finds("leetcode", "leeto", -1);
    finds("aaaaab", "aab", 3);
    finds("abc", "c", 2);
    finds("mississippi", "issip", 4);
}
""",
    versions=[
        dict(
            name='Brute force',
            idea='Try every start position and compare the needle character by character.',
            approach=r"""
**Check every alignment.** For each start `i` from 0 to `n - m`, compare `needle` with `haystack[i..i+m-1]`.

* Time: **O(n·m)** — each of about n alignments may compare up to m characters.
* Space: **O(1)** — a couple of indices.
""",
            code=r"""
class StrStr {
public:
    int strStr(const std::string& haystack, const std::string& needle) {
        int n = std::ssize(haystack), m = std::ssize(needle);
        for (int i = 0; i + m <= n; ++i) {
            int j = 0;
            while (j < m && haystack[i + j] == needle[j]) {
                ++j;
            }
            if (j == m) {
                return i;
            }
        }
        return -1;
    }
};
""",
            tc='n2',
            trace=r"""
function run(h, nd) {
  let comps = 0;
  for (let i = 0; i + nd.length <= h.length; i++) {
    let j = 0;
    while (j < nd.length && h[i + j] === nd[j]) { j++; comps++; }
    if (j < nd.length) comps++;
    const hl = []; for (let t = 0; t < j; t++) hl.push([i + t, 'ok']); if (j < nd.length) hl.push([i + j, 'bad']);
    A.step(j === nd.length ? `Start ${i}: all ${nd.length} characters match.` : `Start ${i}: mismatch after ${j} matching character${j === 1 ? '' : 's'}. Slide the needle by one.`, A.chars('haystack', h, { hl, ptr: [[i, 'start']] }), A.chars('needle', nd), A.vars({ comparisons: comps }));
    if (j === nd.length) { A.step(`The needle starts at ${i}. That took ${comps} character comparisons; KMP avoids re-checking characters.`, A.text('Result', i, 'ok')); return; }
  }
  A.step('No alignment matches.', A.text('Result', -1, 'bad'));
}
A.scenario('Repeated letters', 'haystack = "aaaab", needle = "aab"', () => run('aaaab', 'aab'));
""",
        ),
        dict(
            name='KMP',
            idea='KMP: precompute how far the needle can fall back on a mismatch, so the haystack pointer never moves backwards.',
            approach=r"""
**Knuth–Morris–Pratt.** Build `lps[i]`: the length of the longest proper prefix of `needle[0..i]` that is also its suffix.
Then scan the haystack with `j` matched characters. On a mismatch, fall back to `j = lps[j-1]` instead of restarting,
so the haystack index only moves forward.

* Time: **O(n + m)** — building lps is O(m), and the scan is O(n).
* Space: **O(m)** — the lps table.
""",
            code=r"""
class StrStr {
public:
    int strStr(const std::string& haystack, const std::string& needle) {
        int m = std::ssize(needle);
        std::vector<int> lps(m);
        for (int i = 1, len = 0; i < m;) {
            if (needle[i] == needle[len]) {
                lps[i++] = ++len;
            } else if (len > 0) {
                len = lps[len - 1];
            } else {
                lps[i++] = 0;
            }
        }
        for (int i = 0, j = 0; i < std::ssize(haystack);) {
            if (haystack[i] == needle[j]) {
                ++i;
                ++j;
                if (j == m) {
                    return i - m;
                }
            } else if (j > 0) {
                j = lps[j - 1];
            } else {
                ++i;
            }
        }
        return -1;
    }
};
""",
            trace=r"""
function run(h, nd) {
  const m = nd.length, lps = new Array(m).fill(0);
  for (let i = 1, len = 0; i < m;) { if (nd[i] === nd[len]) lps[i++] = ++len; else if (len) len = lps[len - 1]; else lps[i++] = 0; }
  A.step('First build the fallback table: lps[i] is how many characters still match after a mismatch past position i.', A.chars('needle', nd), A.arr('lps', lps));
  let i = 0, j = 0;
  const view = (hh, nh) => [A.chars('haystack', h, { hl: hh, ptr: [[i, 'i']] }), A.chars('needle', nd, { hl: nh, ptr: [[j, 'j']] }), A.vars({ i, j })];
  while (i < h.length) {
    const mk = []; for (let t = 0; t < j; t++) mk.push([i - j + t, 'ok']);
    if (h[i] === nd[j]) {
      A.step(`'${h[i]}' matches needle[${j}]. Advance both pointers.`, view(mk.concat([[i, 'cur']]), [...Array(j).keys()].map(t => [t, 'ok']).concat([[j, 'cur']])));
      i++; j++;
      if (j === m) { A.step(`All ${m} characters matched. The needle starts at index ${i - m}.`, A.chars('haystack', h, { hl: [...Array(m).keys()].map(t => [i - m + t, 'ok']) }), A.text('Result', i - m, 'ok')); return; }
    } else if (j > 0) {
      A.step(`'${h[i]}' does not match '${nd[j]}'. Instead of restarting, fall back to j = lps[${j - 1}] = ${lps[j - 1]}. i stays put.`, view(mk.concat([[i, 'bad']]), [[j, 'bad']]));
      j = lps[j - 1];
    } else {
      A.step(`'${h[i]}' does not match the first needle character. Move i forward.`, view([[i, 'bad']], [[0, 'bad']]));
      i++;
    }
  }
  A.step('The haystack is exhausted without a full match. The answer is -1.', A.chars('haystack', h), A.text('Result', -1, 'bad'));
}
A.scenario('Fallback in action', 'haystack = "aaaab", needle = "aab"', () => run('aaaab', 'aab'));
A.scenario('Match at the start', 'haystack = "sadbutsad", needle = "sad"', () => run('sadbutsad', 'sad'));
A.scenario('Edge: not found', 'haystack = "leetco", needle = "leeto"', () => run('leetco', 'leeto'));
""",
        ),
    ],
)
