"""67. Add Binary"""

PROBLEM = dict(
    num=67,
    slug='add-binary',
    title='Add Binary',
    diff='Easy',
    topic='Bit Manipulation',
    spec=r"""
Given two binary strings `a` and `b`, return their sum as a binary string.

**Example**
```
a = "11",   b = "1"    → "100"
a = "1010", b = "1011" → "10101"
```

**Constraints**
* `1 <= a.length, b.length <= 10^4`; no leading zeros except "0" itself.
""",
    test=r"""
static AddBinary solution;

static void adds(const std::string& a, const std::string& b, const std::string& expected) {
    expectEqual(expected, solution.addBinary(a, b));
}

TEST(addsTable) {
    adds("11", "1", "100");
    adds("1010", "1011", "10101");
    adds("0", "0", "0");
    adds("1111", "1111", "11110");
}
""",
    versions=[
        dict(
            name='Large integers',
            idea='Parse both numbers in base 2, add them, and convert back.',
            approach=r"""
**Large number arithmetic.** The texts can have 10,000 places, so no built-in type is large enough. The number is stored in groups of 32 bits. Because the base is a power of two, each group is read and written on its own.

* Time: **O(n)** — `n` is the longer length; each place is read, added and written once.
* Space: **O(n)** — the numbers.
""",
            code=r"""
class AddBinary {
public:
    std::string addBinary(const std::string& a, const std::string& b) {
        std::vector<unsigned> x = parse(a), y = parse(b);
        if (x.size() < y.size()) std::swap(x, y);
        unsigned long long carry = 0;
        for (int i = 0; i < std::ssize(x); ++i) {
            carry += x[i];
            if (i < std::ssize(y)) carry += y[i];
            x[i] = static_cast<unsigned>(carry);
            carry >>= 32;
        }
        if (carry > 0) x.push_back(1);
        return toText(x);
    }

private:
    /** Groups of 32 bits, lowest group first. */
    std::vector<unsigned> parse(const std::string& text) {
        std::vector<unsigned> number;
        for (int end = std::ssize(text); end > 0; end -= 32) {
            int start = std::max(0, end - 32);
            number.push_back(static_cast<unsigned>(std::stoul(text.substr(start, end - start), nullptr, 2)));
        }
        return number;
    }

    std::string toText(const std::vector<unsigned>& number) {
        std::string out;
        for (int i = std::ssize(number) - 1; i >= 0; --i) out += std::bitset<32>(number[i]).to_string();
        std::size_t first = out.find('1');
        return first == std::string::npos ? "0" : out.substr(first);
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a, b) {
  const p = BigInt('0b' + a), q = BigInt('0b' + b), W = (s) => [...s].map((c, i) => (c === '1' ? 2 ** (s.length - 1 - i) : 0)); A.step('Read both texts in base 2.', A.chars('a', a), A.chars('b', b)); A.step(`${a} = ${W(a).filter(x => x).join(' + ') || 0} = ${p}.`, A.chars('a', a, { hl: Object.fromEntries([...a].flatMap((c, i) => (c === '1' ? [[i, 'ok']] : []))) })); A.step(`${b} = ${W(b).filter(x => x).join(' + ') || 0} = ${q}.`, A.chars('b', b, { hl: Object.fromEntries([...b].flatMap((c, i) => (c === '1' ? [[i, 'ok']] : []))) })); const s = p + q, r = s.toString(2); A.step(`${p} + ${q} = ${s}.`, A.vars({ sum: String(s) })); A.step(`${s} in base 2 is ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('Four places', '1010 + 1011', () => run('1010', '1011'));
A.scenario('One more place', '11 + 1', () => run('11', '1'));
""",
        ),
        dict(
            name='Right-to-left with carry',
            idea='Add digit by digit from the right with a carry, exactly like on paper.',
            approach=r"""
**Schoolbook addition.** Walk both strings from the end; `sum = carry + bitA + bitB`; append `sum % 2`, carry `sum / 2`. Reverse at the end.

* Time: **O(max(m, n))** — one step per digit.
* Space: **O(max(m, n))** — the result builder.
""",
            code=r"""
class AddBinary {
public:
    std::string addBinary(const std::string& a, const std::string& b) {
        std::string sb;
        int i = std::ssize(a) - 1, j = std::ssize(b) - 1, carry = 0;
        while (i >= 0 || j >= 0 || carry > 0) {
            int sum = carry;
            if (i >= 0) sum += a[i--] - '0';
            if (j >= 0) sum += b[j--] - '0';
            sb += std::to_string(sum % 2);
            carry = sum / 2;
        }
        std::reverse(sb.begin(), sb.end());
        return sb;
    }
};
""",
            trace=r"""
function run(a, b) {
  const w = Math.max(a.length, b.length) + 1, A2 = a.padStart(w, ' '), B2 = b.padStart(w, ' ');
  const out = new Array(w).fill(''); let carry = 0;
  const g = () => [[...A2].map(c => c.trim()), [...B2].map(c => c.trim()), out.slice()];
  A.step('Line the numbers up on the right and add column by column, carrying into the next column.', A.grid('a / b / sum', g()), A.vars({ carry }));
  for (let c = w - 1; c >= 0; c--) {
    const x = A2[c] === '1' ? 1 : 0, y = B2[c] === '1' ? 1 : 0;
    if (A2[c] === ' ' && B2[c] === ' ' && !carry) break;
    const s = x + y + carry; out[c] = String(s % 2);
    A.step(`Column ${w - 1 - c}: ${x} + ${y}${carry ? ' + carry 1' : ''} = ${s}. Write ${s % 2}${s >= 2 ? ', carry 1' : ''}.`, A.grid('a / b / sum', g(), { hl: { [`0,${c}`]: 'cur', [`1,${c}`]: 'cur', [`2,${c}`]: 'ok' } }), A.vars({ carry: s >> 1 }));
    carry = s >> 1;
  }
  A.step(`Sum: ${out.join('')}.`, A.text('Result', out.join(''), 'ok'));
}
A.scenario('1010 + 1011', 'a = "1010", b = "1011"', () => run('1010', '1011'));
A.scenario('Carry out', 'a = "11", b = "1"', () => run('11', '1'));
""",
        ),
    ],
)
