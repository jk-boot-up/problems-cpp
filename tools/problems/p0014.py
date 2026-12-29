"""14. Longest Common Prefix"""

PROBLEM = dict(
    num=14,
    slug='longest-common-prefix',
    title='Longest Common Prefix',
    diff='Easy',
    topic='Array / String',
    spec=r"""
Return the longest common prefix shared by all strings in `strs`, or `""` if there is none.

**Example 1**
```
Input:  strs = ["flower","flow","flight"]
Output: "fl"
```

**Example 2**
```
Input:  strs = ["dog","racecar","car"]
Output: ""
```

**Constraints**
* `1 <= strs.length <= 200`
* `0 <= strs[i].length <= 200`, lowercase English letters
""",
    test=r"""
static LongestCommonPrefix solution;

TEST(sharedPrefix) { expectEqual("fl", solution.longestCommonPrefix({"flower", "flow", "flight"})); }

TEST(noPrefix) { expectEqual("", solution.longestCommonPrefix({"dog", "racecar", "car"})); }

TEST(singleString) { expectEqual("alone", solution.longestCommonPrefix({"alone"})); }

TEST(oneIsPrefixOfOther) { expectEqual("ab", solution.longestCommonPrefix({"abc", "ab"})); }
""",
    versions=[
        dict(
            name='Compare the two extremes',
            idea='After sorting, the first and the last word differ the most.',
            approach=r"""
**Sort the words.** In alphabetical order, all words with a common beginning stand together. If the first and the last word share a prefix, every word between them shares it too. So only these two are compared.

* Time: **O(L · n log n)** — sorting `n` words of length up to `L`.
* Space: **O(n)** — the sorted copy.
""",
            code=r"""
class LongestCommonPrefix {
public:
    std::string longestCommonPrefix(const std::vector<std::string>& strs) {
        std::vector<std::string> sorted = strs;
        std::sort(sorted.begin(), sorted.end());
        std::string first = sorted[0];
        std::string last = sorted.back();
        int length = 0;
        while (length < std::ssize(first) && length < std::ssize(last) && first[length] == last[length]) ++length;
        return first.substr(0, length);
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(W) {
  const s = W.slice().sort(), a = s[0], b = s.at(-1); A.step('The words.', A.arr('strs', W)); A.step('Sort them: the first and the last word differ the most.', A.arr('sorted', s, { hl: { 0: 'cur', [s.length - 1]: 'cur' } })); let n = 0; for (;; n++) { const o = n < a.length && n < b.length && a[n] === b[n], h = Object.fromEntries([...Array(n).keys()].map(i => [i, 'ok'])); A.step(o ? `Both have ${a[n]} at ${n}.` : `Position ${n} is different or one word ends.`, A.chars('first', a, { hl: { ...h, [n]: o ? 'ok' : 'bad' } }), A.chars('last', b, { hl: { ...h, [n]: o ? 'ok' : 'bad' } })); if (!o) break; } A.step(`Common prefix of length ${n}.`, A.vars({ length: n })); A.step(n ? `${a.slice(0, n)}.` : 'Nothing in common.', A.text('Result', `"${a.slice(0, n)}"`, 'ok'));
}
A.scenario('Shared prefix', '["flower","flow","flight"]', () => run(['flower', 'flow', 'flight']));
A.scenario('No common prefix', '["dog","racecar","car"]', () => run(['dog', 'racecar', 'car']));
""",
        ),
        dict(
            name='Vertical scan',
            idea='Compare column by column: the prefix grows until some string ends or differs in that column.',
            approach=r"""
**Vertical scan.** For column `c = 0, 1, …`, check that every string has a character at `c` equal to `strs[0][c]`.
Stop at the first mismatch or end of a string; the prefix is `strs[0].substr(0, c)`.

* Time: **O(S)** — S is the total number of characters; each is compared at most once.
* Space: **O(1)** — apart from the returned substring.
""",
            code=r"""
class LongestCommonPrefix {
public:
    std::string longestCommonPrefix(const std::vector<std::string>& strs) {
        const std::string& first = strs[0];
        for (int c = 0; c < std::ssize(first); ++c) {
            char ch = first[c];
            for (int i = 1; i < std::ssize(strs); ++i) {
                if (c >= std::ssize(strs[i]) || strs[i][c] != ch) {
                    return first.substr(0, c);
                }
            }
        }
        return first;
    }
};
""",
            trace=r"""
function run(strs) {
  const w = Math.max(...strs.map(s => s.length));
  const m = strs.map(s => [...s.padEnd(w, ' ')].map(c => (c === ' ' ? '' : c)));
  const hl = (c, bad) => { const o = []; strs.forEach((s, r) => { for (let x = 0; x < c; x++) o.push([`${r},${x}`, 'ok']); if (c < w) o.push([`${r},${c}`, bad && bad.includes(r) ? 'bad' : 'cur']); }); return o; };
  A.step('Line the strings up and compare them one column at a time.', A.grid('strings', m), A.vars({ prefix: '""' }));
  for (let c = 0; c < strs[0].length; c++) {
    const ch = strs[0][c], bad = strs.map((s, r) => (c >= s.length || s[c] !== ch ? r : -1)).filter(r => r >= 0);
    if (bad.length) {
      A.step(`Column ${c}: ${c >= strs[bad[0]].length ? `"${strs[bad[0]]}" has already ended` : `"${strs[bad[0]]}" has '${strs[bad[0]][c]}' instead of '${ch}'`}. Stop here.`, A.grid('strings', m, { hl: hl(c, bad) }), A.vars({ prefix: `"${strs[0].slice(0, c)}"` }));
      A.step(`The longest common prefix is "${strs[0].slice(0, c)}".`, A.grid('strings', m, { hl: hl(c, []).filter(([k]) => +k.split(',')[1] < c) }), A.text('Result', `"${strs[0].slice(0, c)}"`, 'ok'));
      return;
    }
    A.step(`Column ${c}: every string has '${ch}'. The prefix grows to "${strs[0].slice(0, c + 1)}".`, A.grid('strings', m, { hl: hl(c) }), A.vars({ prefix: `"${strs[0].slice(0, c + 1)}"` }));
  }
  A.step(`The first string is used up, so it is the prefix: "${strs[0]}".`, A.grid('strings', m), A.text('Result', `"${strs[0]}"`, 'ok'));
}
A.scenario('Shared prefix', 'strs = ["flower","flow","flight"]', () => run(['flower', 'flow', 'flight']));
A.scenario('Edge: no common prefix', 'strs = ["dog","racecar","car"]', () => run(['dog', 'racecar', 'car']));
""",
        ),
    ],
)
