"""796. Rotate String"""

PROBLEM = dict(
    num=796,
    slug='rotate-string',
    title='Rotate String',
    diff='Easy',
    topic='String Matching',
    spec=r"""
A shift moves the first character of `s` to its end. Return `true` if `s` can become `goal` after some number of shifts.

**Example**
```
s = "abcde", goal = "cdeab" → true
s = "abcde", goal = "abced" → false
```

**Constraints**
* `1 <= s.length, goal.length <= 100`
""",
    test=r"""
static RotateString solution;

TEST(examples) {
    expectTrue(solution.rotateString("abcde", "cdeab"));
    expectFalse(solution.rotateString("abcde", "abced"));
    expectFalse(solution.rotateString("aa", "a"));
    expectTrue(solution.rotateString("aab", "aba"));
    expectTrue(solution.rotateString("x", "x"));
}
""",
    versions=[
        dict(
            name='Try every shift',
            idea='Compare goal with s starting at every possible offset.',
            approach=r"""
**Compare with an offset.** For each shift `k`, check that `s[(k + i) % n] == goal[i]` for all `i`.

* Time: **O(n²)** — `n` shifts, up to `n` comparisons each.
* Space: **O(1)**
""",
            code=r"""
class RotateString {
public:
    bool rotateString(const std::string& s, const std::string& goal) {
        int n = std::ssize(s);
        if (n != std::ssize(goal)) return false;
        for (int shift = 0; shift < n; ++shift) {
            int i = 0;
            while (i < n && s[(shift + i) % n] == goal[i]) ++i;
            if (i == n) return true;
        }
        return false;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(s, g) {
  const n = s.length; A.step('Try each shift.', A.chars('s', s), A.chars('goal', g));
  for (let k = 0; k < n; k++) { const r = s.slice(k) + s.slice(0, k); let i = 0; while (i < n && r[i] === g[i]) i++; A.step(i === n ? `Shift ${k} gives "${r}": equal.` : `Shift ${k} gives "${r}": differs at position ${i}.`, A.chars('shifted s', r, { hl: i < n ? { [i]: 'bad' } : Object.fromEntries([...r].map((_, j) => [j, 'ok'])) }), A.chars('goal', g, { hl: i < n ? { [i]: 'bad' } : {} })); if (i === n) { A.step('It is a rotation.', A.text('Result', 'true', 'ok')); return; } }
  A.step('No shift works.', A.text('Result', 'false', 'bad'));
}
A.scenario('Shift by two', 'abcde → cdeab', () => run('abcde', 'cdeab'));
A.scenario('Not a rotation', 'abcde → abced', () => run('abcde', 'abced'));
""",
        ),
        dict(
            name='KMP in the doubled string',
            idea='Every rotation of s is a substring of s + s.',
            approach=r"""
**Search s + s.** If the lengths match, `goal` is a rotation exactly if it occurs in `s + s`. KMP finds it without going back in the text: the failure table tells how much of the pattern is still matched after a mismatch.

* Time: **O(n)** — table and search are linear.
* Space: **O(n)** — the failure table.
""",
            code=r"""
class RotateString {
public:
    bool rotateString(const std::string& s, const std::string& goal) {
        int n = std::ssize(s);
        if (n != std::ssize(goal)) return false;
        std::vector<int> fail(n);
        for (int i = 1, k = 0; i < n; ++i) {
            while (k > 0 && goal[i] != goal[k]) k = fail[k - 1];
            if (goal[i] == goal[k]) ++k;
            fail[i] = k;
        }
        for (int i = 0, k = 0; i < 2 * n; ++i) {
            char c = s[i % n];
            while (k > 0 && c != goal[k]) k = fail[k - 1];
            if (c == goal[k]) ++k;
            if (k == n) return true;
        }
        return false;
    }
};
""",
            trace=r"""
function run(s, g) {
  const n = s.length, f = [0], D = s + s; for (let i = 1, k = 0; i < n; i++) { while (k && g[i] !== g[k]) k = f[k - 1]; if (g[i] === g[k]) k++; f[i] = k; }
  A.step(`Write s twice and look for "${g}" in it.`, A.chars('s + s', D), A.chars('goal', g), A.arr('fail', f)); let k = 0;
  for (let i = 0; i < 2 * n; i++) { const o = k; while (k && D[i] !== g[k]) k = f[k - 1]; if (D[i] === g[k]) k++; A.step(k > o ? `'${D[i]}' matches: ${k} of ${n}.` : `'${D[i]}' does not continue the match; ${k} character${k === 1 ? '' : 's'} still fit.`, A.chars('s + s', D, { ...(k ? { range: [i - k + 1, i] } : {}), hl: { [i]: k > o ? 'ok' : 'bad' } }), A.chars('goal', g, { hl: k ? { [k - 1]: 'cur' } : {} })); if (k === n) { A.step('The whole goal was found: it is a rotation.', A.text('Result', 'true', 'ok')); return; } }
  A.step('Not found: it is no rotation.', A.text('Result', 'false', 'bad'));
}
A.scenario('Shift by two', 'abcde → cdeab', () => run('abcde', 'cdeab'));
A.scenario('Not a rotation', 'abcde → abced', () => run('abcde', 'abced'));
""",
        ),
    ],
)
