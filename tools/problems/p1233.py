"""1233. Remove Sub-Folders from the Filesystem"""

PROBLEM = dict(
    num=1233,
    slug='remove-sub-folders-from-the-filesystem',
    title='Remove Sub-Folders from the Filesystem',
    diff='Medium',
    topic='Trie',
    spec=r"""
Remove every folder that lies inside another folder of the list. Return the remaining ones in any order.

**Example**
```
["/a","/a/b","/c/d","/c/d/e","/c/f"] → ["/a","/c/d","/c/f"]
["/a","/a/b/c","/a/b/d"]             → ["/a"]
["/a/b/c","/a/b/ca","/a/b/d"]        → all three
```

**Constraints**
* up to `4 * 10^4` folders of length up to 100
""",
    test=r"""
static RemoveSubFolders solution;

static std::vector<std::string> solve(const std::vector<std::string>& f) {
    std::vector<std::string> out = solution.removeSubfolders(f);
    std::sort(out.begin(), out.end());
    return out;
}

TEST(examples) {
    expectEqual({"/a", "/c/d", "/c/f"}, solve({"/a", "/a/b", "/c/d", "/c/d/e", "/c/f"}));
    expectEqual({"/a"}, solve({"/a", "/a/b/c", "/a/b/d"}));
    expectEqual({"/a/b/c", "/a/b/ca", "/a/b/d"}, solve({"/a/b/c", "/a/b/ca", "/a/b/d"}));
}
""",
    versions=[
        dict(
            name='Look up all parents',
            idea='A folder stays if none of its parent paths is in the set.',
            approach=r"""
**Set of paths.** Put all folders in a hash set. For each folder, cut off the last name again and again and look up the shorter path.

* Time: **O(n · L²)** — up to `L` parents, each hashed with up to `L` characters.
* Space: **O(n · L)** — the set.
""",
            code=r"""
class RemoveSubFolders {
public:
    std::vector<std::string> removeSubfolders(const std::vector<std::string>& folder) {
        MyHashSet<std::string> all;
        for (const std::string& f : folder) all.insert(f);
        std::vector<std::string> out;
        for (const std::string& f : folder) {
            bool inside = false;
            for (int i = static_cast<int>(f.rfind('/')); i > 0 && !inside; i = static_cast<int>(f.rfind('/', i - 1)))
                inside = all.contains(f.substr(0, i));
            if (!inside) out.push_back(f);
        }
        return out;
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(F) {
  const S = new Set(F), o = []; A.step('Put all folders in a set.', A.hashTable('folders', S)); F.forEach((f, i) => { let p = f, hit = null; const t = []; while ((p = p.slice(0, p.lastIndexOf('/')))) { t.push(p); if (S.has(p)) { hit = p; break; } } if (!hit) o.push(f); A.step(`${f}: ${t.length ? `look up ${t.join(', ')}` : 'it has no parent'}. ${hit ? `${hit} is in the set: remove.` : 'Keep.'}`, A.arr('folder', F, { hl: { [i]: hit ? 'bad' : 'ok' } }), A.arr('answer', o, { noIdx: true })); }); A.step(`${o.length} folders remain.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('LeetCode example', 'five folders', () => run(['/a', '/a/b', '/c/d', '/c/d/e', '/c/f']));
""",
        ),
        dict(
            name='Sort and compare with the last kept',
            idea='After sorting, a parent comes directly before its sub-folders.',
            approach=r"""
**Alphabetical order.** Sort the paths. A sub-folder starts with its parent plus `/`, so compare each path only with the last folder kept.

* Time: **O(n log n · L)** — sorting strings of length up to `L`.
* Space: **O(n)** — the answer and the sort buffer.
""",
            code=r"""
class RemoveSubFolders {
public:
    std::vector<std::string> removeSubfolders(const std::vector<std::string>& folder) {
        std::vector<std::string> sorted = folder;
        std::sort(sorted.begin(), sorted.end());
        std::vector<std::string> out;
        for (const std::string& f : sorted)
            if (out.empty() || !f.starts_with(out.back() + "/")) out.push_back(f);
        return out;
    }
};
""",
            tc='nlogn',
            sc='n',
            trace=r"""
function run(F) {
  A.step('Unsorted list.', A.arr('folder', F, { noIdx: true })); F = F.slice().sort(); const o = []; A.step('Sort: parents come before their sub-folders.', A.arr('folder', F, { noIdx: true })); F.forEach((f, i) => { const p = o.at(-1), s = p && f.startsWith(p + '/'); if (!s) o.push(f); A.step(s ? `${f} starts with ${p}/: a sub-folder.` : `${f} is ${p ? `not inside ${p}` : 'the first'}: keep it.`, A.arr('folder', F, { noIdx: true, hl: { [i]: s ? 'bad' : 'ok' } }), A.arr('answer', o, { noIdx: true })); }); A.step(`${o.length} folders remain.`, A.arr('Result', o, { noIdx: true }));
}
A.scenario('LeetCode example', 'five folders', () => run(['/c/d/e', '/a', '/c/f', '/a/b', '/c/d']));
""",
        ),
        dict(
            name='Trie of folder names',
            idea='Build a tree of folder names and stop at the first marked folder on each path.',
            approach=r"""
**Tree of names.** Insert all paths, one folder name per level, and mark where a listed folder ends. Then walk the tree from the root: when a marked node is reached, add it to the answer and do not go deeper.

* Time: **O(C)** — `C` characters in all paths, expected for the hash maps.
* Space: **O(C)** — the tree.
""",
            code=r"""
class RemoveSubFolders {
    struct Node {
        MyHashMap<std::string, std::unique_ptr<Node>> children;
        std::string path;  // empty unless a folder ends here
    };

public:
    std::vector<std::string> removeSubfolders(const std::vector<std::string>& folder) {
        Node root;
        for (const std::string& f : folder) {
            Node* at = &root;
            for (const std::string& name : split(f.substr(1), '/')) {
                std::unique_ptr<Node>& child = at->children[name];
                if (child == nullptr) child = std::make_unique<Node>();
                at = child.get();
            }
            at->path = f;
        }
        std::vector<std::string> out;
        collect(root, out);
        return out;
    }

private:
    void collect(const Node& node, std::vector<std::string>& out) {
        if (!node.path.empty()) {
            out.push_back(node.path);
            return;
        }
        for (const auto& child : node.children) collect(*child.value, out);
    }
};
""",
            trace=r"""
function run(F) {
  const N = [{ id: '/', x: 230, y: 25 }], E = [], has = { '/': 1 }, mk = {}, out = []; const lay = () => { const L = {}; N.slice(1).sort((a, b) => (a.id < b.id ? -1 : 1)).forEach(n => { const d = n.id.split('/').length - 1; L[d] = (L[d] || 0) + 1; n.x = L[d] * 105; n.y = 25 + d * 65; }); }; const V = hl => A.graph('folders', N, E, { hl: { ...mk, ...hl } }); A.step('Insert the paths into a tree of names.', A.arr('folder', F)); F.forEach((f, i) => { let p = ''; for (const n of f.slice(1).split('/')) { const q = `${p}/${n}`; if (!has[q]) { has[q] = 1; N.push({ id: q, label: n }); E.push([p || '/', q]); } p = q; } lay(); mk[f] = 'alt'; A.step(`Insert ${f} and mark its end.`, A.arr('folder', F, { hl: { [i]: 'cur' } }), V({ [f]: 'cur' })); }); const walk = p => { if (mk[p]) { out.push(p); A.step(`${p} is marked: keep it and ignore everything below.`, V({ [p]: 'ok' }), A.arr('answer', out, { noIdx: true })); return; } E.filter(e => e[0] === p).forEach(e => walk(e[1])); }; walk('/'); A.step(`${out.length} folder${out.length > 1 ? 's' : ''} remain.`, A.arr('Result', out, { noIdx: true }));
}
A.scenario('LeetCode example', 'five folders', () => run(['/a', '/a/b', '/c/d', '/c/d/e', '/c/f']));
A.scenario('Similar names', '/a/b and /a/bc', () => run(['/a/b', '/a/bc', '/a/b/d']));
""",
        ),
    ],
)
