"""1108. Defanging an IP Address"""

PROBLEM = dict(
    num=1108,
    slug='defanging-an-ip-address',
    title='Defanging an IP Address',
    diff='Easy',
    topic='Strings',
    spec=r"""
Return the IP address with every `.` replaced by `[.]`.

**Example**
```
"1.1.1.1" → "1[.]1[.]1[.]1"
```

**Constraints**
* a valid IPv4 address
""",
    test=r"""
static DefangIpAddress solution;

TEST(examples) {
    expectEqual("1[.]1[.]1[.]1", solution.defangIPaddr("1.1.1.1"));
    expectEqual("255[.]100[.]50[.]0", solution.defangIPaddr("255.100.50.0"));
}
""",
    versions=[
        dict(
            name='Library replace',
            idea='Let a replace function do the work.',
            approach=r"""
**One call.** `replace` works with plain text; `replaceAll` would treat the dot as a regular expression.

* Time: **O(n)** — one pass inside the library.
* Space: **O(n)** — the result.
""",
            code=r"""
class DefangIpAddress {
public:
    std::string defangIPaddr(const std::string& address) { return replaceAll(address, ".", "[.]"); }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(s) {
  const p = s.split('.'); A.step('Find all dots.', A.chars('address', s, { hl: Object.fromEntries([...s].map((c, i) => [i, c === '.' ? 'cur' : ''])) })); A.step('The parts between them stay unchanged.', A.arr('parts', p, { noIdx: true })); let o = p[0]; for (let i = 1; i < p.length; i++) { o += '[.]' + p[i]; A.step(`Join with [.]: "${o}".`, A.arr('parts', p, { noIdx: true, hl: { [i]: 'ok' } }), A.chars('result', o)); } A.step('Done.', A.text('Result', o, 'ok'));
}
A.scenario('Short address', '"1.1.1.1"', () => run('1.1.1.1'));
""",
        ),
        dict(
            name='Copy with replacement',
            idea='Copy all characters and write [.] for each dot.',
            approach=r"""
**One pass.** Append each character to a builder; a dot is appended together with its brackets.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the result.
""",
            code=r"""
class DefangIpAddress {
public:
    std::string defangIPaddr(const std::string& address) {
        std::string out;
        for (char c : address) {
            if (c == '.') out += "[.]";
            else out += c;
        }
        return out;
    }
};
""",
            trace=r"""
function run(s) {
  let o = ''; A.step('Copy character by character.', A.chars('address', s)); [...s].forEach((c, i) => { o += c === '.' ? '[.]' : c; A.step(c === '.' ? 'A dot becomes [.].' : `Copy ${c}.`, A.chars('address', s, { hl: { [i]: c === '.' ? 'ok' : 'cur' } }), A.chars('result', o)); }); A.step('Done.', A.text('Result', o, 'ok'));
}
A.scenario('Short address', '"1.1.1.1"', () => run('1.1.1.1'));
A.scenario('Longer numbers', '"10.0.25.7"', () => run('10.0.25.7'));
""",
        ),
    ],
)
