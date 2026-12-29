"""468. Validate IP Address"""

PROBLEM = dict(
    num=468,
    slug='validate-ip-address',
    title='Validate IP Address',
    diff='Medium',
    topic='Strings',
    spec=r"""
Return `"IPv4"`, `"IPv6"` or `"Neither"`. IPv4 has four decimal parts from 0 to 255 without leading zeros, separated by dots. IPv6 has eight parts of 1 to 4 hexadecimal digits, separated by colons
(leading zeros allowed).

**Example**
```
"172.16.254.1"                     → "IPv4"
"2001:0db8:85a3:0:0:8A2E:0370:7334" → "IPv6"
"256.256.256.256"                  → "Neither"
```

**Constraints**
* only English letters, digits, `.` and `:`
""",
    test=r"""
static ValidateIPAddress solution;

TEST(examples) {
    expectEqual("IPv4", solution.validIPAddress("172.16.254.1"));
    expectEqual("IPv6", solution.validIPAddress("2001:0db8:85a3:0:0:8A2E:0370:7334"));
    expectEqual("Neither", solution.validIPAddress("256.256.256.256"));
    expectEqual("Neither", solution.validIPAddress("192.168.01.1"));
    expectEqual("Neither", solution.validIPAddress("1.1.1.1."));
    expectEqual("Neither", solution.validIPAddress("2001:0db8:85a3::8A2E:037j:7334"));
    expectEqual("Neither", solution.validIPAddress("02001:0db8:85a3:0000:0000:8a2e:0370:7334"));
    expectEqual("IPv4", solution.validIPAddress("0.0.0.0"));
}
""",
    versions=[
        dict(
            name='Regular expressions',
            idea='Describe each format with one pattern and match the whole string.',
            approach=r"""
**Patterns.** An IPv4 part is `25[0-5]`, `2[0-4]d`, `1dd`, or one or two digits without a leading zero. An IPv6 part is 1 to 4 hex digits. Repeat each with its separator.

* Time: **O(n)** — the patterns need no real backtracking.
* Space: **O(1)** — compiled once.
""",
            code=r"""
class ValidateIPAddress {
public:
    std::string validIPAddress(const std::string& queryIP) {
        static const std::string V4 = "(25[0-5]|2[0-4]\\d|1\\d\\d|[1-9]?\\d)";
        static const std::string V6 = "[0-9a-fA-F]{1,4}";
        static const std::regex IPV4(V4 + "(\\." + V4 + "){3}");
        static const std::regex IPV6(V6 + "(:" + V6 + "){7}");
        if (std::regex_match(queryIP, IPV4)) return "IPv4";
        if (std::regex_match(queryIP, IPV6)) return "IPv6";
        return "Neither";
    }
};
""",
            tc='n',
            sc='1',
            trace=r"""
function run(list) {
  const p = '(25[0-5]|2[0-4]\\d|1\\d\\d|[1-9]?\\d)', a = new RegExp(`^${p}(\\.${p}){3}$`), b = /^[0-9a-f]{1,4}(:[0-9a-f]{1,4}){7}$/i;
  A.step('One IPv4 part is 250–255, 200–249, 100–199 or 0–99.', A.text('IPv4 part', p)); A.step('One IPv6 part is one to four hexadecimal digits.', A.text('IPv6 part', '[0-9a-fA-F]{1,4}'));
  list.forEach(s => { const r = a.test(s) ? 'IPv4' : b.test(s) ? 'IPv6' : 'Neither'; A.step(`"${s}": ${r}.`, A.text('address', s), A.text('Result', r, r === 'Neither' ? 'bad' : 'ok')); });
}
A.scenario('Four addresses', 'pattern matching', () => run(['172.16.254.1', '2001:0db8:85a3:0:0:8A2E:0370:7334', '256.1.1.1', '192.168.01.1']));
""",
        ),
        dict(
            name='Split and check each part',
            idea='The separator decides the type; then every part must pass a short list of rules.',
            approach=r"""
**Validate parts.** Split at every separator and keep empty parts, also at the end. For IPv4 require four parts, each 1 to 3 digits, no leading zero unless it is `0`, and at most 255. For IPv6
require eight parts, each 1 to 4 hex digits.

* Time: **O(n)** — every character is looked at a constant number of times.
* Space: **O(n)** — the parts.
""",
            code=r"""
class ValidateIPAddress {
public:
    std::string validIPAddress(const std::string& queryIP) {
        std::vector<std::string> v4 = parts(queryIP, '.'), v6 = parts(queryIP, ':');
        if (v4.size() == 4 && std::all_of(v4.begin(), v4.end(), isV4Part)) return "IPv4";
        if (v6.size() == 8 && std::all_of(v6.begin(), v6.end(), isV6Part)) return "IPv6";
        return "Neither";
    }

private:
    /** Splits at every separator and keeps empty parts, because "1.2.3." must be rejected. */
    static std::vector<std::string> parts(const std::string& s, char separator) {
        std::vector<std::string> out(1);
        for (char c : s) {
            if (c == separator) out.emplace_back();
            else out.back() += c;
        }
        return out;
    }

    static bool isV4Part(const std::string& p) {
        if (p.empty() || p.size() > 3 || (p.size() > 1 && p[0] == '0')) return false;
        int value = 0;
        for (char c : p) {
            if (c < '0' || c > '9') return false;
            value = value * 10 + c - '0';
        }
        return value <= 255;
    }

    static bool isV6Part(const std::string& p) {
        if (p.empty() || p.size() > 4) return false;
        for (char c : p) {
            bool hex = (c >= '0' && c <= '9') || (c >= 'a' && c <= 'f') || (c >= 'A' && c <= 'F');
            if (!hex) return false;
        }
        return true;
    }
};
""",
            trace=r"""
function run(ip) {
  const v4 = ip.includes('.'), p = ip.split(v4 ? '.' : ':'), need = v4 ? 4 : 8; A.step(`${v4 ? 'Dots: try IPv4' : 'Colons: try IPv6'}. Split into ${p.length} parts; ${need} are needed.`, A.arr('parts', p));
  if (p.length !== need) { A.step('The number of parts is wrong.', A.arr('parts', p)); A.step('Neither.', A.text('Result', 'Neither', 'bad')); return; }
  for (let i = 0; i < p.length; i++) { const x = p[i]; let why = ''; if (!x) why = 'is empty'; else if (v4) why = !/^\d+$/.test(x) ? 'is not a number' : x.length > 1 && x[0] === '0' ? 'has a leading zero' : +x > 255 ? 'is above 255' : ''; else why = x.length > 4 ? 'has more than four digits' : !/^[0-9a-f]+$/i.test(x) ? 'has a character that is not hexadecimal' : ''; A.step(`"${x}" ${why || 'is fine'}.`, A.arr('parts', p, { hl: { ...Object.fromEntries(p.slice(0, i).map((_, k) => [k, 'ok'])), [i]: why ? 'bad' : 'ok' } })); if (why) { A.step('One bad part is enough: Neither.', A.text('Result', 'Neither', 'bad')); return; } }
  A.step(`Every part is valid: ${v4 ? 'IPv4' : 'IPv6'}.`, A.text('Result', v4 ? 'IPv4' : 'IPv6', 'ok'));
}
A.scenario('Valid IPv4', '172.16.254.1', () => run('172.16.254.1'));
A.scenario('Valid IPv6', '8 groups', () => run('2001:0db8:85a3:0:0:8A2E:0370:7334'));
A.scenario('Leading zero', '192.168.01.1', () => run('192.168.01.1'));
""",
        ),
    ],
)
