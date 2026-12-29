"""721. Accounts Merge"""

PROBLEM = dict(
    num=721,
    slug='accounts-merge',
    title='Accounts Merge',
    diff='Medium',
    topic='Union Find',
    spec=r"""
`accounts[i]` is a name followed by emails. Accounts that share an email belong to the same person (equal names alone prove nothing). Merge them and
return each person's name followed by their emails in sorted order.

**Example**
```
[[John, johnsmith@, john_newyork@], [John, johnsmith@, john00@], [Mary, mary@], [John, johnnybravo@]]
→ [[John, john00@, john_newyork@, johnsmith@], [Mary, mary@], [John, johnnybravo@]]
```

**Constraints**
* `1 <= accounts.length <= 1000`, `2 <= accounts[i].length <= 10`
""",
    test=r"""
static AccountsMerge solution;

static std::set<std::vector<std::string>> merged(const std::vector<std::vector<std::string>>& accounts) {
    return asSet(solution.accountsMerge(accounts));
}

TEST(examples) {
    expectEqual(
        std::set<std::vector<std::string>>{
            {"John", "john00@m", "john_ny@m", "johnsmith@m"}, {"Mary", "mary@m"}, {"John", "bravo@m"}},
        merged({{"John", "johnsmith@m", "john_ny@m"},
                {"John", "johnsmith@m", "john00@m"},
                {"Mary", "mary@m"},
                {"John", "bravo@m"}}));
    expectEqual(std::set<std::vector<std::string>>{{"A", "a", "b", "c", "d"}},
                merged({{"A", "a", "b"}, {"A", "c", "d"}, {"A", "b", "c"}}));
}
""",
    versions=[
        dict(
            name='DFS on the email graph',
            idea='Connect the emails of an account to each other and collect each connected component with a depth-first search.',
            approach=r"""
**Emails as nodes.** Link the first email of each account to all its others. Two accounts sharing an email then become one connected component. Walk each
unvisited component, sort its emails and put the name in front.

* Time: **O(E log E)** — building and walking is linear; sorting dominates.
* Space: **O(E)** — the adjacency lists.
""",
            code=r"""
class AccountsMerge {
public:
    std::vector<std::vector<std::string>> accountsMerge(const std::vector<std::vector<std::string>>& accounts) {
        MyHashMap<std::string, std::vector<std::string>> graph;
        for (const std::vector<std::string>& account : accounts) {
            const std::string& first = account[1];
            for (int i = 1; i < std::ssize(account); ++i) {
                graph[first].push_back(account[i]);
                graph[account[i]].push_back(first);
            }
        }
        MyHashSet<std::string> seen;
        std::vector<std::vector<std::string>> merged;
        for (const std::vector<std::string>& account : accounts) {
            if (!seen.insert(account[1])) continue;
            std::vector<std::string> emails;
            std::stack<std::string> stack;
            stack.push(account[1]);
            while (!stack.empty()) {
                std::string email = stack.top();
                stack.pop();
                emails.push_back(email);
                for (const std::string& next : graph.at(email)) {
                    if (seen.insert(next)) stack.push(next);
                }
            }
            std::sort(emails.begin(), emails.end());
            emails.insert(emails.begin(), account[0]);
            merged.push_back(std::move(emails));
        }
        return merged;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(acc) {
  const em = [...new Set(acc.flatMap(a => a.slice(1)))], edges = acc.flatMap(a => a.slice(2).map(e => [a[1], e])), nodes = em.map(e => ({ id: e, label: e })), hl = {}, out = [], seen = new Set();
  A.step('Each email is a node. Link the emails that appear in one account.', A.grid('accounts', acc), A.graph('emails', nodes, edges));
  for (const a of acc) { if (seen.has(a[1])) { A.step(`"${a[1]}" was already collected.`, A.graph('emails', nodes, edges, { hl })); continue; } const st = [a[1]], comp = []; seen.add(a[1]); while (st.length) { const e = st.pop(); comp.push(e); hl[e] = ['cur', 'ok', 'alt', 'sel'][out.length % 4]; edges.forEach(([x, y]) => { const o = x === e ? y : y === e ? x : null; if (o && !seen.has(o)) { seen.add(o); st.push(o); } }); } out.push([a[0], ...comp.sort()]); A.step(`From "${a[1]}" we reach ${comp.join(', ')}. All belong to ${a[0]}.`, A.graph('emails', nodes, edges, { hl }), A.grid('merged', out)); }
  A.step(`${out.length} people remain.`, A.grid('Result', out));
}
A.scenario('Two Johns', '4 accounts', () => run([['John', 'smith@', 'ny@'], ['John', 'smith@', '00@'], ['Mary', 'mary@'], ['John', 'bravo@']]));
""",
        ),
        dict(
            name='Union–find on accounts',
            idea='Two accounts that share an email belong to one person: union them, then collect the emails of each group.',
            approach=r"""
**Group by shared email.** Remember the first account that listed each email. When another account lists it again, union the two accounts. Afterwards
add every email to the list of its account's root and sort each list.

* Time: **O(E log E)** — `E` emails in total; sorting dominates.
* Space: **O(E)** — the email map and the groups.
""",
            code=r"""
class AccountsMerge {
public:
    std::vector<std::vector<std::string>> accountsMerge(const std::vector<std::vector<std::string>>& accounts) {
        int n = std::ssize(accounts);
        std::vector<int> parent(n);
        std::iota(parent.begin(), parent.end(), 0);
        MyHashMap<std::string, int> owner;
        for (int i = 0; i < n; ++i) {
            for (int j = 1; j < std::ssize(accounts[i]); ++j) {
                const std::string& email = accounts[i][j];
                if (!owner.putIfAbsent(email, i)) parent[find(parent, i)] = find(parent, owner.at(email));
            }
        }
        std::vector<std::vector<std::string>> groups(n);
        for (const auto& e : owner) groups[find(parent, e.value)].push_back(e.key);
        std::vector<std::vector<std::string>> merged;
        for (int i = 0; i < n; ++i) {
            std::vector<std::string>& emails = groups[i];
            if (emails.empty()) continue;
            std::sort(emails.begin(), emails.end());
            emails.insert(emails.begin(), accounts[i][0]);
            merged.push_back(emails);
        }
        return merged;
    }

private:
    int find(std::vector<int>& parent, int x) {
        while (parent[x] != x) x = parent[x] = parent[parent[x]];
        return x;
    }
};
""",
            trace=r"""
function run(acc) {
  const p = acc.map((_, i) => i), f = x => { while (p[x] !== x) x = p[x]; return x; }, own = new Map(); const G = hl => A.grid('accounts', acc, { hl });
  A.step('Every account starts as its own group.', G({}), A.arr('parent', p));
  acc.forEach((a, i) => a.slice(1).forEach((e, j) => { if (own.has(e)) { const o = own.get(e); p[f(i)] = f(o); A.step(`"${e}" was already in account ${o}: account ${i} is the same person.`, G({ [`${i},${j + 1}`]: 'ok', [`${o},0`]: 'sel' }), A.arr('parent', p, { hl: { [i]: 'ok' } })); } else { own.set(e, i); A.step(`"${e}" is first seen in account ${i}.`, G({ [`${i},${j + 1}`]: 'cur' }), A.arr('parent', p)); } }));
  const g = {}; [...own].forEach(([e, i]) => (g[f(i)] ||= []).push(e)); const out = Object.entries(g).map(([i, l]) => [acc[i][0], ...l.sort()]);
  A.step('Collect the emails of each group under its root and sort them.', A.grid('Result', out));
}
A.scenario('Two Johns', '4 accounts', () => run([['John', 'smith@', 'ny@'], ['John', 'smith@', '00@'], ['Mary', 'mary@'], ['John', 'bravo@']]));
A.scenario('A late link', 'the third account joins the first two', () => run([['Ann', 'a@', 'b@'], ['Ann', 'c@', 'd@'], ['Ann', 'b@', 'c@']]));
""",
        ),
    ],
)
