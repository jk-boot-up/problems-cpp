"""609. Find Duplicate File in System"""

PROBLEM = dict(
    num=609,
    slug='find-duplicate-file-in-system',
    title='Find Duplicate File in System',
    diff='Medium',
    topic='Hashmap',
    spec=r"""
Each entry of `paths` has the form `"dir name1(content1) name2(content2) …"`. Return all groups of at least two files with the same content, as full paths, in any order.

**Example**
```
["root/a 1.txt(abcd) 2.txt(efgh)", "root/c 3.txt(abcd)", "root/c/d 4.txt(efgh)"]
→ [["root/a/2.txt","root/c/d/4.txt"], ["root/a/1.txt","root/c/3.txt"]]
```

**Constraints**
* up to `5 * 10^5` characters in total
""",
    test=r"""
static DuplicateFiles solution;

static std::set<std::set<std::string>> solve(const std::vector<std::string>& paths) {
    std::set<std::set<std::string>> out;
    for (const std::vector<std::string>& group : solution.findDuplicate(paths)) out.insert(asSet(group));
    return out;
}

TEST(examples) {
    expectEqual(
        {{"root/4.txt", "root/a/2.txt", "root/c/d/4.txt"}, {"root/a/1.txt", "root/c/3.txt"}},
        solve({"root/a 1.txt(abcd) 2.txt(efgh)", "root/c 3.txt(abcd)", "root/c/d 4.txt(efgh)", "root 4.txt(efgh)"}));
    expectEqual({}, solve({"root/a 1.txt(x)", "root/b 1.txt(y)"}));
}
""",
    versions=[
        dict(
            name='Compare all files',
            idea='Compare each file with all later ones that are not grouped yet.',
            approach=r"""
**Brute force.** Parse all files first. For each file without a group, collect every later file with the same content.

* Time: **O(f² · c)** — `f` files with contents of length `c`.
* Space: **O(n)** — the parsed files.
""",
            code=r"""
class DuplicateFiles {
public:
    std::vector<std::vector<std::string>> findDuplicate(const std::vector<std::string>& paths) {
        std::vector<std::vector<std::string>> files;  // path and content
        for (const std::string& line : paths) {
            std::vector<std::string> parts = split(line, ' ');
            for (int i = 1; i < std::ssize(parts); ++i) {
                int open = static_cast<int>(parts[i].find('('));
                files.push_back({parts[0] + "/" + parts[i].substr(0, open), parts[i].substr(open)});
            }
        }
        std::vector<bool> done(files.size());
        std::vector<std::vector<std::string>> groups;
        for (int i = 0; i < std::ssize(done); ++i) {
            if (done[i]) continue;
            std::vector<std::string> same = {files[i][0]};
            for (int j = i + 1; j < std::ssize(done); ++j) {
                if (files[i][1] != files[j][1]) continue;
                same.push_back(files[j][0]);
                done[j] = true;
            }
            if (std::ssize(same) > 1) groups.push_back(same);
        }
        return groups;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(P) {
  const F = P.flatMap(l => { const [d, ...f] = l.split(' '); return f.map(x => { const [n, c] = x.slice(0, -1).split('('); return [`${d}/${n}`, c]; }); }), L = F.map(f => `${f[0]}: ${f[1]}`), D = {}, g = []; A.step('List all files with their contents.', A.arr('files', L, { noIdx: true })); F.forEach((f, i) => { if (D[i]) { A.step(`${f[0]} already belongs to a group.`, A.arr('files', L, { noIdx: true, hl: { [i]: 'alt' } })); return; } const s = F.map((x, j) => j).filter(j => j > i && F[j][1] === f[1]); s.forEach(j => (D[j] = 1)); if (s.length) g.push([i, ...s].map(j => F[j][0]).join(', ')); A.step(`${f[0]}: ${s.length ? `same content as ${s.map(j => F[j][0]).join(', ')}` : 'no later file is equal'}.`, A.arr('files', L, { noIdx: true, hl: { [i]: 'cur', ...Object.fromEntries(s.map(j => [j, 'ok'])) } })); }); A.step('All files are compared.', A.arr('Result', g, { noIdx: true }));
}
A.scenario('Two groups', '3 directories', () => run(['root/a 1.txt(abcd) 2.txt(efgh)', 'root/c 3.txt(abcd)', 'root/c/d 4.txt(efgh)']));
""",
        ),
        dict(
            name='Group paths by content',
            idea='Use the content of a file as the key and collect all paths with this key.',
            approach=r"""
**Content as key.** Split each line at the spaces; the first part is the directory. For every file, cut out the name and the content between the brackets. Append the path to the list of this content. Lists with two or more paths are the answer.

* Time: **O(n)** — `n` is the total number of characters.
* Space: **O(n)** — contents and paths.
""",
            code=r"""
class DuplicateFiles {
public:
    std::vector<std::vector<std::string>> findDuplicate(const std::vector<std::string>& paths) {
        MyHashMap<std::string, std::vector<std::string>> byContent;
        for (const std::string& line : paths) {
            std::vector<std::string> parts = split(line, ' ');
            for (int i = 1; i < std::ssize(parts); ++i) {
                int open = static_cast<int>(parts[i].find('('));
                std::string content = parts[i].substr(open + 1, std::ssize(parts[i]) - open - 2);
                byContent[content].push_back(parts[0] + "/" + parts[i].substr(0, open));
            }
        }
        std::vector<std::vector<std::string>> groups;
        for (const std::vector<std::string>& files : byContent.values())
            if (std::ssize(files) > 1) groups.push_back(files);
        return groups;
    }
};
""",
            trace=r"""
function run(P) {
  const m = {}; A.step('Each line is a directory with its files.', A.arr('paths', P, { noIdx: true })); P.forEach((l, i) => { const [d, ...f] = l.split(' '); f.forEach(x => { const [n, c] = x.slice(0, -1).split('('); (m[c] ||= []).push(`${d}/${n}`); A.step(`${d}/${n} contains "${c}".`, A.arr('paths', P, { noIdx: true, hl: { [i]: 'cur' } }), A.map('files by content', Object.fromEntries(Object.entries(m).map(([k, v]) => [k, v.join(', ')])), { hl: c })); }); }); const g = Object.values(m).filter(v => v.length > 1); A.step(`${g.length} group${g.length === 1 ? '' : 's'} with at least two files.`, A.arr('Result', g.map(v => v.join(', ')), { noIdx: true }));
}
A.scenario('Two groups', '3 directories', () => run(['root/a 1.txt(abcd) 2.txt(efgh)', 'root/c 3.txt(abcd)', 'root/c/d 4.txt(efgh)']));
A.scenario('One unique file', '2 directories', () => run(['home a.txt(hi) b.txt(yo)', 'home/x c.txt(hi) d.txt(hi)']));
""",
        ),
    ],
)
