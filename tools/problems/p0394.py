"""394. Decode String"""

PROBLEM = dict(
    num=394,
    slug='decode-string',
    title='Decode String',
    diff='Medium',
    topic='Stack',
    spec=r"""
Decode a string encoded as `k[encoded]`, meaning `encoded` repeated `k` times. Encodings may be nested; digits only appear as repeat counts.

**Example**
```
"3[a]2[bc]" → "aaabcbc",   "3[a2[c]]" → "accaccacc",   "2[abc]3[cd]ef" → "abcabccdcdcdef"
```

**Constraints**
* `1 <= s.length <= 30`; output length at most `10^5`.
""",
    test=r"""
static DecodeString solution;

static void decodes(const std::string& s, const std::string& expected) {
    expectEqual(expected, solution.decodeString(s));
}

TEST(decodesTable) {
    decodes("3[a]2[bc]", "aaabcbc");
    decodes("3[a2[c]]", "accaccacc");
    decodes("2[abc]3[cd]ef", "abcabccdcdcdef");
    decodes("10[a]", "aaaaaaaaaa");
}
""",
    versions=[
        dict(
            name='Recursion',
            idea='Each opening bracket starts a call that decodes the inner part.',
            approach=r"""
**The call stack replaces the stacks.** A shared position moves through the string. `decode` reads letters until a closing bracket or the end. After a number, it skips the bracket, calls itself for the inner part and repeats the answer.

* Time: **O(output)** — every letter of the output is written once per nesting level.
* Space: **O(output)** — the parts and the recursion depth.
""",
            code=r"""
class DecodeString {
    std::string s;
    int pos = 0;

public:
    std::string decodeString(const std::string& s) {
        this->s = s;
        pos = 0;
        return decode();
    }

private:
    std::string decode() {
        std::string out;
        while (pos < std::ssize(s) && s[pos] != ']') {
            if (!std::isdigit(s[pos])) {
                out += s[pos++];
                continue;
            }
            int count = 0;
            while (s[pos] != '[') count = 10 * count + s[pos++] - '0';
            ++pos;  // [
            std::string inner = decode();
            ++pos;  // ]
            out += repeat(inner, count);
        }
        return out;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  let p = 0; const K = []; const V = o => [A.chars('s', s, { hl: { [p]: 'cur' } }), A.stack('open calls', K.slice()), A.text('text of this call', o || '(empty)')]; const f = () => { let o = ''; while (p < s.length && s[p] !== ']') { if (!/\d/.test(s[p])) { o += s[p]; A.step(`Letter ${s[p]}.`, V(o)); p++; continue; } let c = 0; while (s[p] !== '[') c = 10 * c + +s[p++]; A.step(`${c} times: call for the part in the bracket.`, V(o)); p++; K.push(`${c} × […]`); const i = f(); A.step(`The bracket is closed: ${i} ${c} times.`, V(o + i.repeat(c))); K.pop(); p++; o += i.repeat(c); } return o; }; A.step('Begin with the outer call.', V('')); const r = f(); A.step(`${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Nested', '3[a2[c]]', () => run('3[a2[c]]'));
A.scenario('One after the other', '2[ab]3[c]d', () => run('2[ab]3[c]d'));
""",
        ),
        dict(
            name='Two stacks',
            idea="On '[', save the current string and repeat count; on ']', repeat the inner string and append it to the saved one.",
            approach=r"""
**Stacks of context.** Build the current string and current number. On `[`, push both and reset. On `]`, pop the outer string and count, and
set `current = outer + current × count`.

* Time: **O(output)** — every output character is written a constant number of times per nesting level.
* Space: **O(output)** — the builders and stacks.
""",
            code=r"""
class DecodeString {
public:
    std::string decodeString(const std::string& s) {
        std::stack<int> counts;
        std::stack<std::string> outer;
        std::string cur;
        int k = 0;
        for (char c : s) {
            if (std::isdigit(c)) {
                k = k * 10 + (c - '0');
            } else if (c == '[') {
                counts.push(k);
                outer.push(cur);
                cur = std::string();
                k = 0;
            } else if (c == ']') {
                std::string prev = std::move(outer.top());
                outer.pop();
                prev += repeat(cur, counts.top());
                counts.pop();
                cur = prev;
            } else {
                cur += c;
            }
        }
        return cur;
    }
};
""",
            trace=r"""
function run(s) {
  const counts = [], outer = []; let cur = '', k = 0;
  const view = (msg, i) => A.step(msg, A.chars('s', s, { hl: { [i]: 'cur' } }), A.stack('saved (string, count)', outer.map((o, t) => `"${o}" ×${counts[t]}`)), A.vars({ current: `"${cur}"`, k }));
  [...s].forEach((c, i) => {
    if (/\d/.test(c)) { k = k * 10 + +c; view(`Digit ${c}: repeat count ${k}.`, i); }
    else if (c === '[') { counts.push(k); outer.push(cur); cur = ''; k = 0; view("'[': save the current string and count, then start fresh inside the brackets.", i); }
    else if (c === ']') { const n = counts.pop(), o = outer.pop(); cur = o + cur.repeat(n); view(`']': repeat the inner string ${n} times and append it to the saved string.`, i); }
    else { cur += c; view(`Letter '${c}'.`, i); }
  });
  A.step(`Decoded: "${cur}".`, A.text('Result', cur, 'ok'));
}
A.scenario('Nested', 's = "3[a2[c]]"', () => run('3[a2[c]]'));
""",
        ),
    ],
)
