"""1209. Remove All Adjacent Duplicates in String II"""

PROBLEM = dict(
    num=1209,
    slug='remove-all-adjacent-duplicates-in-string-ii',
    title='Remove All Adjacent Duplicates in String II',
    diff='Medium',
    topic='Stack',
    spec=r"""
Repeatedly remove `k` adjacent equal letters from `s` until no such group remains. Return the final string.

**Example**
```
s = "abcd",                 k = 2 → "abcd"
s = "deeedbbcccbdaa",       k = 3 → "aa"
s = "pbbcggttciiippooaais", k = 2 → "ps"
```

**Constraints**
* `1 <= s.length <= 10^5`, `2 <= k <= 10^4`
""",
    test=r"""
static RemoveAdjacentDuplicatesII solution;

static void removes(const std::string& s, int k, const std::string& expected) {
    expectEqual(expected, solution.removeDuplicates(s, k));
}

TEST(removesTable) {
    removes("abcd", 2, "abcd");
    removes("deeedbbcccbdaa", 3, "aa");
    removes("pbbcggttciiippooaais", 2, "ps");
    removes("aaaa", 2, "");
    removes("aaaaa", 3, "aa");
}
""",
    versions=[
        dict(
            name='Search the next group again and again',
            idea='Find k equal neighbours, delete them, and begin from the front.',
            approach=r"""
**Simulation.** After each deletion, new groups can arise at the joint, so the search starts again.

* Time: **O(n² / k)** — up to `n / k` deletions with one pass each.
* Space: **O(n)** — the text.
""",
            code=r"""
class RemoveAdjacentDuplicatesII {
public:
    std::string removeDuplicates(const std::string& s, int k) {
        std::string text = s;
        int start;
        while ((start = findGroup(text, k)) >= 0) text.erase(start, k);
        return text;
    }

private:
    int findGroup(const std::string& text, int k) {
        int run = 0;
        for (int i = 0; i < std::ssize(text); ++i) {
            run = i > 0 && text[i] == text[i - 1] ? run + 1 : 1;
            if (run == k) return i - k + 1;
        }
        return -1;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(s, k) {
  A.step(`Search ${k} equal neighbours.`, A.chars('s', s)); for (;;) { let r = 0, f = -1; for (let i = 0; i < s.length && f < 0; i++) { r = i && s[i] === s[i - 1] ? r + 1 : 1; if (r === k) f = i - k + 1; } if (f < 0) break; A.step(`${s.slice(f, f + k)} begins at ${f}: delete it.`, A.chars('s', s, { hl: Object.fromEntries([...Array(k).keys()].map(i => [f + i, 'bad'])) })); s = s.slice(0, f) + s.slice(f + k); A.step(`${s.length} letter${s.length === 1 ? '' : 's'} left.`, A.chars('s', s || ' ', { hl: { [f - 1]: 'cur', [f]: 'cur' } })); } A.step('No group is left.', A.chars('s', s || ' ')); A.step(`"${s}".`, A.text('Result', `"${s}"`, 'ok'));
}
A.scenario('One group opens the next', '"deeedbbcccbdaa", k = 3', () => run('deeedbbcccbdaa', 3));
A.scenario('Pairs', '"abba", k = 2', () => run('abba', 2));
""",
        ),
        dict(
            name='Stack of runs',
            idea='Keep a stack of (letter, run length); when a run reaches k, pop it.',
            approach=r"""
**Runs on a stack.** Push each letter: if it matches the top run, increase that run's count, else push a new run of 1. When a count hits
`k`, pop the run; the runs on either side can now merge naturally on the next push. Rebuild the string from the remaining runs.

* Time: **O(n)** — each letter changes only the top of the stack.
* Space: **O(n)** — the stack of runs.
""",
            code=r"""
class RemoveAdjacentDuplicatesII {
public:
    std::string removeDuplicates(const std::string& s, int k) {
        struct Run {
            char letter;
            int count;
        };
        std::vector<Run> stack;
        for (char c : s) {
            if (!stack.empty() && stack.back().letter == c) {
                if (++stack.back().count == k) stack.pop_back();
            } else {
                stack.push_back({c, 1});
            }
        }
        std::string out;
        for (const Run& run : stack) out.append(run.count, run.letter);
        return out;
    }
};
""",
            trace=r"""
function run(s, k) {
  const st = [];
  A.step(`Keep runs of equal letters on a stack. A run of ${k} disappears.`, A.chars('s', s), A.stack('runs', st));
  [...s].forEach((c, i) => {
    let say;
    if (st.length && st[st.length - 1][0] === c) { st[st.length - 1][1]++; if (st[st.length - 1][1] === k) { st.pop(); say = `'${c}' completes a run of ${k}: remove it.`; } else say = `'${c}' extends the run to ${st[st.length - 1][1]}.`; }
    else { st.push([c, 1]); say = `'${c}' starts a new run.`; }
    A.step(say, A.chars('s', s, { hl: { [i]: say.includes('remove') ? 'bad' : 'cur' } }), A.stack('runs', st.map(([ch, n]) => `${ch} × ${n}`)));
  });
  const out = st.map(([c, n]) => c.repeat(n)).join('');
  A.step(`What remains: "${out}".`, A.text('Result', `"${out}"`, 'ok'));
}
A.scenario('Cascade', '"deeedbbcccbdaa", k = 3', () => run('deeedbbcccbdaa', 3));
""",
        ),
    ],
)
