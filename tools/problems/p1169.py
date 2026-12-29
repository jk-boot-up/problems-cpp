"""1169. Invalid Transactions"""

PROBLEM = dict(
    num=1169,
    slug='invalid-transactions',
    title='Invalid Transactions',
    diff='Medium',
    topic='Sorting',
    spec=r"""
A transaction `"name,time,amount,city"` is possibly invalid if its amount is over 1000, or if the same name has a transaction in another city at most 60 minutes away. Return all possibly invalid ones in any order.

**Example**
```
["alice,20,800,mtv","alice,50,100,beijing"] → both
["alice,20,800,mtv","alice,50,1200,mtv"]    → ["alice,50,1200,mtv"]
```

**Constraints**
* up to `1000` transactions
""",
    test=r"""
static InvalidTransactions solution;

static std::vector<std::string> solve(const std::vector<std::string>& t) {
    std::vector<std::string> out = solution.invalidTransactions(t);
    std::sort(out.begin(), out.end());
    return out;
}

TEST(examples) {
    expectEqual({"alice,20,800,mtv", "alice,50,100,beijing"}, solve({"alice,20,800,mtv", "alice,50,100,beijing"}));
    expectEqual({"alice,50,1200,mtv"}, solve({"alice,20,800,mtv", "alice,50,1200,mtv"}));
    expectEqual({"bob,50,1200,mtv"}, solve({"alice,20,800,mtv", "bob,50,1200,mtv"}));
    expectEqual({}, solve({"a,0,10,x", "a,61,10,y"}));
    expectEqual({"a,0,10,x", "a,0,10,x", "a,60,10,y"}, solve({"a,0,10,x", "a,60,10,y", "a,0,10,x"}));
}
""",
    versions=[
        dict(
            name='Compare all pairs',
            idea='Check every transaction against every other.',
            approach=r"""
**Direct definition.** A transaction is invalid if its amount is too high or if some other has the same name, another city and a time difference of at most 60.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the parsed fields.
""",
            code=r"""
class InvalidTransactions {
public:
    std::vector<std::string> invalidTransactions(const std::vector<std::string>& transactions) {
        std::vector<std::vector<std::string>> p(transactions.size());
        for (int i = 0; i < std::ssize(p); ++i) p[i] = split(transactions[i], ',');
        std::vector<std::string> invalid;
        for (int i = 0; i < std::ssize(p); ++i) {
            bool bad = std::stoi(p[i][2]) > 1000;
            for (int j = 0; j < std::ssize(p) && !bad; ++j)
                bad =
                    p[i][0] == p[j][0] && p[i][3] != p[j][3] && std::abs(std::stoi(p[i][1]) - std::stoi(p[j][1])) <= 60;
            if (bad) invalid.push_back(transactions[i]);
        }
        return invalid;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(T) {
  const P = T.map(t => t.split(',')), o = []; A.step('Compare every transaction with all others.', A.arr('transactions', T, { noIdx: true })); P.forEach((p, i) => { const big = +p[2] > 1000, j = P.findIndex(q => q[0] === p[0] && q[3] !== p[3] && Math.abs(q[1] - p[1]) <= 60), bad = big || j >= 0; if (bad) o.push(T[i]); A.step(`${T[i]}: ${big ? 'amount over 1000' : j >= 0 ? `conflicts with ${T[j]}` : 'no conflict'}.`, A.arr('transactions', T, { noIdx: true, hl: { [i]: bad ? 'bad' : 'ok', ...(j >= 0 && !big ? { [j]: 'alt' } : {}) } }), A.arr('invalid', o, { noIdx: true })); }); A.step(`${o.length} possibly invalid.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('Two cities, one large amount', 'alice and bob', () => run(['alice,20,800,mtv', 'bob,50,1200,mtv', 'alice,50,100,beijing', 'alice,130,90,mtv']));
""",
        ),
        dict(
            name='Window of 60 minutes per name',
            idea="Sort each person's transactions by time; a transaction is suspicious if its 60-minute neighbourhood holds a second city.",
            approach=r"""
**Count cities in a window.** Group by name and sort by time. For each transaction, the window contains all of this person's transactions within 60 minutes before and after. A map counts the cities inside; two or more cities mean the transaction conflicts with some other. Both window ends only move forward.

* Time: **O(n log n)** — sorting; the windows are linear.
* Space: **O(n)** — groups and counts.
""",
            code=r"""
class InvalidTransactions {
    struct Entry {
        std::string line;
        int time;
        int amount;
        std::string city;
    };

public:
    std::vector<std::string> invalidTransactions(const std::vector<std::string>& transactions) {
        MyHashMap<std::string, std::vector<Entry>> byName;
        for (const std::string& line : transactions) {
            std::vector<std::string> p = split(line, ',');
            byName[p[0]].push_back(Entry{line, std::stoi(p[1]), std::stoi(p[2]), p[3]});
        }
        std::vector<std::string> invalid;
        for (std::vector<Entry> list : byName.values()) {
            std::stable_sort(list.begin(), list.end(), [](const Entry& a, const Entry& b) { return a.time < b.time; });
            MyHashMap<std::string, int> cities;
            int from = 0, to = 0;
            for (const Entry& e : list) {
                while (to < std::ssize(list) && list[to].time <= e.time + 60) ++cities[list[to++].city];
                for (; list[from].time < e.time - 60; ++from)
                    if ((--cities[list[from].city]) == 0) cities.erase(list[from].city);
                if (e.amount > 1000 || std::ssize(cities) > 1) invalid.push_back(e.line);
            }
        }
        return invalid;
    }
};
""",
            trace=r"""
function run(T) {
  const P = T.map(t => { const p = t.split(','); return { l: t, n: p[0], t: +p[1], a: +p[2], c: p[3] }; }), out = []; A.step('Group the transactions by name and sort them by time.', A.arr('transactions', T, { noIdx: true })); for (const n of [...new Set(P.map(p => p.n))]) { const L = P.filter(p => p.n === n).sort((a, b) => a.t - b.t); L.forEach((e, i) => { const w = L.map(x => Math.abs(x.t - e.t) <= 60), C = [...new Set(L.filter((_, k) => w[k]).map(x => x.c))], big = e.a > 1000, bad = big || C.length > 1; if (bad) out.push(e.l); A.step(`${n} at ${e.t}: cities within 60 minutes: ${C.join(', ')}. ${big ? `Amount ${e.a} is over 1000. ` : ''}${bad ? 'Possibly invalid.' : 'Fine.'}`, A.arr(`${n}, by time`, L.map(x => `${x.t} ${x.c} ${x.a}`), { noIdx: true, hl: { ...Object.fromEntries(w.map((x, k) => [k, x ? 'sel' : ''])), [i]: bad ? 'bad' : 'ok' } }), A.arr('invalid', out, { noIdx: true })); }); } A.step(`${out.length} possibly invalid.`, A.arr('Result', out, { noIdx: true }));
}
A.scenario('Two cities, one large amount', 'alice and bob', () => run(['alice,20,800,mtv', 'bob,50,1200,mtv', 'alice,50,100,beijing', 'alice,130,90,mtv']));
A.scenario('Just over an hour', 'alice only', () => run(['alice,0,100,rome', 'alice,61,100,oslo', 'alice,100,50,oslo']));
""",
        ),
    ],
)
