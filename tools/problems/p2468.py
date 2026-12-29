"""2468. Split Message Based on Limit"""

PROBLEM = dict(
    num=2468,
    slug='split-message-based-on-limit',
    title='Split Message Based on Limit',
    diff='Hard',
    topic='Enumeration',
    spec=r"""
Split `message` into parts with the suffix `<a/b>` (part `a` of `b`). All parts have exactly the length `limit`, only the last one may be shorter. Use as few parts as possible; return an empty array if it is impossible.

**Example**
```
"short message", limit = 15 → ["short mess<1/2>","age<2/2>"]
```

**Constraints**
* up to `10^4` letters and spaces, `1 <= limit <= 10^4`
""",
    test=r"""
static SplitMessage solution;

TEST(examples) {
    expectEqual({"short mess<1/2>", "age<2/2>"}, solution.splitMessage("short message", 15));
    expectEqual({"thi<1/14>", "s i<2/14>", "s r<3/14>", "eal<4/14>", "ly <5/14>", "a v<6/14>", "ery<7/14>", " aw<8/14>",
                 "eso<9/14>", "me<10/14>", " m<11/14>", "es<12/14>", "sa<13/14>", "ge<14/14>"},
                solution.splitMessage("this is really a very awesome message", 9));
    expectEqual({}, solution.splitMessage("abc", 5));
    expectEqual({"hi<1/1>"}, solution.splitMessage("hi", 7));
}
""",
    versions=[
        dict(
            name='Really split every time',
            idea='Cut the message for 1, 2, 3, … parts until everything fits.',
            approach=r"""
**Simulation.** For each number of parts, add up the space part by part. No formula is needed, but the work is repeated.

* Time: **O(n²)** — up to `n` attempts with up to `n` parts.
* Space: **O(n)** — the parts.
""",
            code=r"""
class SplitMessage {
public:
    std::vector<std::string> splitMessage(const std::string& message, int limit) {
        for (int parts = 1; parts <= std::ssize(message); ++parts) {
            std::vector<std::string> out;
            int from = 0;
            for (int i = 1; i <= parts; ++i) {
                std::string suffix = std::string("<") + std::to_string(i) + "/" + std::to_string(parts) + ">";
                int space = limit - std::ssize(suffix);
                if (space <= 0) return {};
                int to = std::min(static_cast<int>(message.size()), from + space);
                out.push_back(message.substr(from, to - from) + suffix);
                from = to;
            }
            if (from == std::ssize(message)) return out;
        }
        return {};
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(m, l) {
  A.step(`Try 1, 2, 3, … parts of length ${l}.`, A.chars('message', m)); for (let b = 1; b <= m.length; b++) { const R = []; let f = 0; for (let i = 1; i <= b; i++) { const s = `<${i}/${b}>`, t = Math.min(m.length, f + l - s.length); R.push(m.slice(f, t) + s); f = t; } const o = f === m.length; A.step(`${b} part${b > 1 ? 's' : ''}: ${o ? 'everything fits' : `${m.length - f} characters are left over`}.`, A.chars('message', m, { hl: Object.fromEntries([...m].map((_, i) => [i, i < f ? 'ok' : 'bad'])) }), A.arr('parts', R)); if (o) { A.step(`${b} parts.`, A.arr('Result', R)); return; } } }
A.scenario('Several parts', 'limit = 9', () => run('hello my friend', 9));
""",
        ),
        dict(
            name='Find the number of parts first',
            idea='For a given number of parts, the space for the message is easy to compute; take the smallest number that is enough.',
            approach=r"""
**Count digits.** With `b` parts, all suffixes together take `3b` characters for `<`, `/`, `>`, then `b · len(b)` for the totals, and the digits of all numbers 1 to `b`. The last sum grows with `b`. The parts are enough if `b · limit` minus these characters is at least the message length. If not even one character fits beside `<b/b>`, stop. Then cut the message.

* Time: **O(n)** — at most `n` tests, then one pass.
* Space: **O(n)** — the parts.
""",
            code=r"""
class SplitMessage {
public:
    std::vector<std::string> splitMessage(const std::string& message, int limit) {
        int parts = 0, digits = 0;  // digits of all numbers 1 .. parts
        while (true) {
            ++parts;
            int length = std::ssize(std::to_string(parts));
            digits += length;
            if (3 + 2 * length >= limit) return {};
            if (parts * (limit - 3 - length) - digits >= std::ssize(message)) break;
        }
        std::vector<std::string> out(parts);
        for (int i = 1, from = 0; i <= parts; ++i) {
            std::string suffix = std::string("<") + std::to_string(i) + "/" + std::to_string(parts) + ">";
            int to = std::min(static_cast<int>(message.size()), from + limit - static_cast<int>(suffix.size()));
            out[i - 1] = message.substr(from, to - from) + suffix;
            from = to;
        }
        return out;
    }
};
""",
            trace=r"""
function run(m, l) {
  let b = 0, d = 0; A.step(`${m.length} characters, parts of length ${l}.`, A.chars('message', m)); for (;;) { b++; const g = String(b).length; d += g; if (3 + 2 * g >= l) { A.step(`${b} parts: the suffix <${b}/${b}> alone already fills ${l} characters.`, A.vars({ parts: b })); A.step('No larger number helps.', A.vars({ 'suffix length': 3 + 2 * g, limit: l })); A.step('Impossible.', A.vars({ parts: 'none' })); A.step('Empty answer.', A.text('Result', '[]', 'bad')); return; } const s = b * (l - 3 - g) - d, o = s >= m.length; A.step(`${b} part${b > 1 ? 's' : ''}: ${b} · ${l} − ${3 * b} − ${b * g} − ${d} = ${s} characters of space, ${o ? 'enough' : 'too few'}.`, A.vars({ parts: b, space: s, needed: m.length })); if (o) break; } const R = []; for (let i = 1, f = 0; i <= b; i++) { const s = `<${i}/${b}>`, t = Math.min(m.length, f + l - s.length); R.push(m.slice(f, t) + s); A.step(`Part ${i}: ${t - f} characters and ${s}.`, A.chars('message', m, { range: [f, t - 1] }), A.arr('parts', R)); f = t; } A.step(`${b} part${b > 1 ? 's' : ''}.`, A.arr('Result', R));
}
A.scenario('Several parts', 'limit = 9', () => run('hello my friend', 9));
A.scenario('Two parts', 'limit = 15', () => run('short message', 15));
A.scenario('Suffix is too long', 'limit = 5', () => run('abc', 5));
""",
        ),
    ],
)
