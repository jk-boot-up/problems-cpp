"""811. Subdomain Visit Count"""

PROBLEM = dict(
    num=811,
    slug='subdomain-visit-count',
    title='Subdomain Visit Count',
    diff='Medium',
    topic='Hash Map',
    spec=r"""
Each entry is `"count domain"`. A visit to `discuss.leetcode.com` also counts for `leetcode.com` and `com`. Return the total counts of all domains in the same format, in any order.

**Example**
```
["9001 discuss.leetcode.com"] → ["9001 discuss.leetcode.com","9001 leetcode.com","9001 com"]
```

**Constraints**
* up to `100` entries with two or three parts
""",
    test=r"""
static SubdomainVisits solution;

static std::set<std::string> visits(const std::vector<std::string>& in) {
    std::vector<std::string> out = solution.subdomainVisits(in);
    std::set<std::string> set = asSet(out);
    expectEqual(static_cast<int>(out.size()), std::ssize(set));
    return set;
}

TEST(examples) {
    expectEqual(std::set<std::string>{"9001 leetcode.com", "9001 discuss.leetcode.com", "9001 com"},
                visits({"9001 discuss.leetcode.com"}));
    expectEqual(std::set<std::string>{"901 mail.com", "50 yahoo.com", "900 google.mail.com", "5 wiki.org", "5 org",
                                      "1 intel.mail.com", "951 com"},
                visits({"900 google.mail.com", "50 yahoo.com", "1 intel.mail.com", "5 wiki.org"}));
}
""",
    versions=[
        dict(
            name='Trie from right to left',
            idea='Store the parts of the domains in a tree, beginning with the last one.',
            approach=r"""
**Tree of parts.** `com` is a child of the root, `leetcode` a child of `com`, and so on. Each node on the way gets the count; a common ending is stored only once.

* Time: **O(L)** — each part once.
* Space: **O(L)** — the nodes.
""",
            code=r"""
class SubdomainVisits {
    struct Node {
        std::map<std::string, Node> children;
        int visits = 0;
    };

public:
    std::vector<std::string> subdomainVisits(const std::vector<std::string>& cpdomains) {
        Node root;
        for (const std::string& entry : cpdomains) {
            std::vector<std::string> parts = split(replaceAll(entry, " ", "."), '.');  // count, then the names
            Node* node = &root;
            for (int i = std::ssize(parts) - 1; i > 0; --i) {
                node = &node->children[parts[i]];
                node->visits += std::stoi(parts[0]);
            }
        }
        std::vector<std::string> out;
        collect(root, "", out);
        return out;
    }

private:
    void collect(const Node& node, const std::string& domain, std::vector<std::string>& out) {
        for (const auto& [part, child] : node.children) {
            std::string name = part + domain;
            out.push_back(std::to_string(child.visits) + " " + name);
            collect(child, "." + name, out);
        }
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(P) {
  const N = [{ id: 'root', label: '·', x: 230, y: 30 }], E = [], X = { com: [140, 110], org: [370, 110], 'mail.com': [70, 190], 'yahoo.com': [230, 190], 'wiki.org': [370, 190], 'google.mail.com': [40, 270], 'intel.mail.com': [150, 270] }, V = {}; const G = h => A.graph('trie', N.map(n => ({ ...n, label: n.id in V ? `${n.label} ${V[n.id]}` : n.label })), E, { directed: true, hl: h }); A.step('The root stands for the end of every domain.', G({}), A.arr('entries', P, { noIdx: true })); P.forEach((e, i) => { const [c, d] = e.split(' '), p = d.split('.'); let u = 'root'; for (let k = p.length - 1; k >= 0; k--) { const t = p.slice(k).join('.'); if (!(t in V)) { V[t] = 0; N.push({ id: t, label: p[k], x: X[t][0], y: X[t][1] }); E.push([u, t]); } V[t] += +c; A.step(`${t}: add ${c}, now ${V[t]}.`, G({ [t]: 'cur' }), A.arr('entries', P, { noIdx: true, hl: { [i]: 'cur' } })); u = t; } }); A.step(`${N.length - 1} domains.`, A.arr('Result', Object.entries(V).map(([k, v]) => `${v} ${k}`), { noIdx: true }));
}
A.scenario('Shared parents', '4 entries', () => run(['900 google.mail.com', '50 yahoo.com', '1 intel.mail.com', '5 wiki.org']));
""",
        ),
        dict(
            name='Count every suffix',
            idea='A visit counts for the domain itself and for each part after a dot.',
            approach=r"""
**Hash map from domain to count.** Read the number, then cut off the first part of the domain again and again until no dot is left. Add the number for each remaining text.

* Time: **O(L)** — total length of all entries; a domain has at most three parts.
* Space: **O(L)** — the map.
""",
            code=r"""
class SubdomainVisits {
public:
    std::vector<std::string> subdomainVisits(const std::vector<std::string>& cpdomains) {
        MyHashMap<std::string, int> visits;
        for (const std::string& entry : cpdomains) {
            int space = static_cast<int>(entry.find(' ')), count = std::stoi(entry.substr(0, space));
            for (int cut = space; cut >= 0; cut = static_cast<int>(entry.find('.', cut + 1)))
                visits[entry.substr(cut + 1)] += count;
        }
        std::vector<std::string> out;
        for (const std::string& domain : visits.keys()) out.push_back(std::to_string(visits.at(domain)) + " " + domain);
        return out;
    }
};
""",
            trace=r"""
function run(P) {
  const M = {}; A.step('Read the entries one by one.', A.arr('entries', P, { noIdx: true })); P.forEach((e, i) => { const [c, d] = e.split(' '), p = d.split('.'); for (let k = 0; k < p.length; k++) { const t = p.slice(k).join('.'); M[t] = (M[t] || 0) + +c; A.step(`Add ${c} to ${t}.`, A.arr('entries', P, { noIdx: true, hl: { [i]: 'cur' } }), A.map('visits', M, { hl: t })); } }); A.step(`${Object.keys(M).length} domains.`, A.arr('Result', Object.entries(M).map(([k, v]) => `${v} ${k}`), { noIdx: true }));
}
A.scenario('One long domain', '1 entry', () => run(['9001 discuss.leetcode.com']));
A.scenario('Shared parents', '4 entries', () => run(['900 google.mail.com', '50 yahoo.com', '1 intel.mail.com', '5 wiki.org']));
""",
        ),
    ],
)
