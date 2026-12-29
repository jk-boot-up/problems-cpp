"""929. Unique Email Addresses"""

PROBLEM = dict(
    num=929,
    slug='unique-email-addresses',
    title='Unique Email Addresses',
    diff='Easy',
    topic='Hash Map',
    spec=r"""
In the part before `@`, dots are ignored and everything from the first `+` on is ignored. The domain counts as it is. Return how many different addresses receive mail.

**Example**
```
["test.email+alex@leetcode.com","test.e.mail+bob.cathy@leetcode.com","testemail+david@lee.tcode.com"] → 2
["a@leetcode.com","b@leetcode.com","c@leetcode.com"] → 3
```

**Constraints**
* up to `100` addresses with up to `100` characters
""",
    test=r"""
static UniqueEmails solution;

TEST(examples) {
    expectEqual(2, solution.numUniqueEmails({"test.email+alex@leetcode.com", "test.e.mail+bob.cathy@leetcode.com",
                                             "testemail+david@lee.tcode.com"}));
    expectEqual(3, solution.numUniqueEmails({"a@leetcode.com", "b@leetcode.com", "c@leetcode.com"}));
    expectEqual(1, solution.numUniqueEmails({"a.b@x.com", "ab+@x.com", "a.b.+c.d@x.com"}));
}
""",
    versions=[
        dict(
            name='Compare with all earlier ones',
            idea='Compare two addresses character by character and skip what is ignored.',
            approach=r"""
**Two pointers instead of a set.** While both pointers are in the local names, skip dots, and jump from a plus sign to the `@`. An address counts if it differs from all earlier ones.

* Time: **O(n² · l)** — all pairs of `n` addresses of length `l`.
* Space: **O(1)**
""",
            code=r"""
class UniqueEmails {
public:
    int numUniqueEmails(const std::vector<std::string>& emails) {
        int count = 0;
        for (int i = 0; i < std::ssize(emails); ++i) {
            int j = 0;
            while (j < i && !same(emails[i], emails[j])) ++j;
            if (j == i) ++count;
        }
        return count;
    }

private:
    bool same(const std::string& a, const std::string& b) {
        int i = 0, j = 0;
        while (true) {
            i = skip(a, i);
            j = skip(b, j);
            if (a[i] != b[j]) return false;
            if (a[i] == '@') return a.substr(i) == b.substr(j);
            ++i;
            ++j;
        }
    }

    int skip(const std::string& s, int i) {
        while (s[i] == '.') ++i;
        return s[i] == '+' ? static_cast<int>(s.find('@')) : i;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(M) {
  const N = e => { const [l, d] = e.split('@'); return `${l.split('+')[0].replaceAll('.', '')}@${d}`; }; let c = 0; const H = {}; A.step('Compare each address with the earlier ones.', A.arr('emails', M, { noIdx: true })); M.forEach((e, i) => { let j = 0; while (j < i && N(M[j]) !== N(e)) { A.step(`${e} differs from ${M[j]}.`, A.arr('emails', M, { noIdx: true, hl: { ...H, [i]: 'cur', [j]: 'alt' } }), A.vars({ count: c })); j++; } const o = j === i; if (o) c++; H[i] = o ? 'ok' : 'bad'; A.step(o ? `${e} is new.` : `${e} is the same as ${M[j]}.`, A.arr('emails', M, { noIdx: true, hl: H }), A.vars({ count: c })); }); A.step(`${c} different addresses.`, A.text('Result', c, 'ok'));
}
A.scenario('Two receivers', '3 addresses', () => run(['test.email+alex@leetcode.com', 'test.e.mail+bob.cathy@leetcode.com', 'testemail+david@lee.tcode.com']));
""",
        ),
        dict(
            name='Normal form in a set',
            idea='Bring each address into its normal form and count the different ones.',
            approach=r"""
**Normalize.** Cut the local name at the first `+`, remove its dots and append the domain. A set keeps each normal form once.

* Time: **O(L)** — `L` is the number of all characters.
* Space: **O(L)** — the set.
""",
            code=r"""
class UniqueEmails {
public:
    int numUniqueEmails(const std::vector<std::string>& emails) {
        MyHashSet<std::string> seen;
        for (const std::string& e : emails) {
            int at = static_cast<int>(e.find('@')), plus = static_cast<int>(e.find('+'));
            std::string local = replaceAll(e.substr(0, plus < 0 || plus > at ? at : plus), ".", "");
            seen.insert(local + e.substr(at));
        }
        return std::ssize(seen);
    }
};
""",
            trace=r"""
function run(M) {
  const S = new Set(); A.step('Bring each address into its normal form.', A.arr('emails', M, { noIdx: true })); M.forEach((e, i) => { const [l, d] = e.split('@'), c = l.split('+')[0]; A.step(`${e}: ${c === l ? 'no plus sign' : `cut at the plus sign, ${c} is left`}.`, A.arr('emails', M, { noIdx: true, hl: { [i]: 'cur' } }), A.vars({ local: c, domain: d })); const n = `${c.replaceAll('.', '')}@${d}`, o = S.has(n); S.add(n); A.step(`Without dots: ${n}${o ? ', known already' : ', new'}.`, A.arr('emails', M, { noIdx: true, hl: { [i]: o ? 'bad' : 'ok' } }), A.hashTable('normal forms', S, { hl: n })); }); A.step(`${S.size} different addresses.`, A.text('Result', S.size, 'ok'));
}
A.scenario('Two receivers', '3 addresses', () => run(['test.email+alex@leetcode.com', 'test.e.mail+bob.cathy@leetcode.com', 'testemail+david@lee.tcode.com']));
A.scenario('Dots in the domain count', '3 addresses', () => run(['a.b@x.com', 'ab+c@x.com', 'ab@xc.om']));
""",
        ),
    ],
)
