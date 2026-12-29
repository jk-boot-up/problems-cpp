"""71. Simplify Path"""

PROBLEM = dict(
    num=71,
    slug='simplify-path',
    title='Simplify Path',
    diff='Medium',
    topic='Stack',
    spec=r"""
Convert an absolute Unix-style `path` to its **canonical** form:
* `.` means the current directory and `..` the parent directory (staying at `/` if already there);
* multiple slashes count as one; other names, including `...`, are directory names;
* the result starts with one `/`, separates directories with single slashes and has no trailing slash.

**Example 1**
```
Input:  path = "/home//foo/"
Output: "/home/foo"
```

**Example 2**
```
Input:  path = "/a/./b/../../c/"
Output: "/c"
```

**Example 3**
```
Input:  path = "/.../a/../b/c/../d/./"
Output: "/.../b/d"
```

**Constraints**
* `1 <= path.length <= 3000`; letters, digits, `.`, `/`, `_`; starts with `/`.
""",
    test=r"""
static SimplifyPath solution;

static void simplifies(const std::string& path, const std::string& expected) {
    expectEqual(expected, solution.simplifyPath(path));
}

TEST(simplifiesTable) {
    simplifies("/home/", "/home");
    simplifies("/home//foo/", "/home/foo");
    simplifies("/home/user/Documents/../Pictures", "/home/user/Pictures");
    simplifies("/../", "/");
    simplifies("/.../a/../b/c/../d/./", "/.../b/d");
    simplifies("/a/./b/../../c/", "/c");
}
""",
    versions=[
        dict(
            name='From the right',
            idea='Read the parts backwards and count how many must be skipped.',
            approach=r"""
**Look at the end first.** A `..` removes the next real name to its left. So go from the last part to the first and count the open `..`. A name is dropped if the counter is above 0; otherwise it surely belongs to the result and is put in front.

* Time: **O(n)** — one pass; the names are joined at the end.
* Space: **O(n)** — the parts.
""",
            code=r"""
class SimplifyPath {
public:
    std::string simplifyPath(const std::string& path) {
        std::vector<std::string> parts = split(path, '/');
        std::vector<std::string> names;  // collected from the last one to the first
        int skip = 0;
        for (int i = std::ssize(parts) - 1; i >= 0; --i) {
            if (parts[i].empty() || parts[i] == ".") continue;
            if (parts[i] == "..") ++skip;
            else if (skip > 0) --skip;
            else names.push_back(parts[i]);
        }
        std::reverse(names.begin(), names.end());
        return "/" + join(names, "/");
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(p) {
  const P = p.split('/').filter(x => x), N = []; let k = 0; const H = {}; A.step('Split at the slashes and begin at the end.', A.arr('parts', P)); for (let i = P.length - 1; i >= 0; i--) { const x = P[i]; let t; if (x === '.') { t = 'A single dot changes nothing.'; H[i] = 'sel'; } else if (x === '..') { k++; t = 'Two dots: skip one more name.'; H[i] = 'alt'; } else if (k) { k--; t = `${x} is removed by two dots further right.`; H[i] = 'bad'; } else { N.unshift(x); t = `${x} belongs to the path.`; H[i] = 'ok'; } A.step(t, A.arr('parts', P, { hl: { ...H } }), A.arr('names', N, { noIdx: true }), A.vars({ skip: k })); } A.step(`/${N.join('/')}.`, A.text('Result', `/${N.join('/')}`, 'ok'));
}
A.scenario('Up and down', '/a/./b/../../c/', () => run('/a/./b/../../c/'));
A.scenario('Three dots are a name', '/.../a/../b//c/', () => run('/.../a/../b//c/'));
""",
        ),
        dict(
            name='Stack of directories',
            idea="Split on '/', push real directory names, pop on '..', ignore '.' and empty parts.",
            approach=r"""
**Stack.** Split on `/`. Skip empty parts and `.`; for `..` pop if possible; otherwise push the name. Join the stack from bottom
to top with `/`.

* Time: **O(n)** — splitting and joining are linear.
* Space: **O(n)** — the parts and the stack.
""",
            code=r"""
class SimplifyPath {
public:
    std::string simplifyPath(const std::string& path) {
        std::vector<std::string> stack;
        for (const std::string& part : split(path, '/')) {
            if (part.empty() || part == ".") continue;
            if (part == "..") {
                if (!stack.empty()) stack.pop_back();
            } else {
                stack.push_back(part);
            }
        }
        return "/" + join(stack, "/");
    }
};
""",
            trace=r"""
function run(path) {
  const parts = path.split('/'), st = [];
  A.step('Split the path on slashes and process each part.', A.text('path', path), A.arr('parts', parts.map(p => p || '∅')));
  parts.forEach((p, i) => {
    const show = A.arr('parts', parts.map(x => x || '∅'), { hl: { [i]: p === '..' ? 'bad' : p && p !== '.' ? 'ok' : 'dim' } });
    if (!p || p === '.') A.step(p ? '"." means the current directory. Ignore it.' : 'An empty part comes from repeated or edge slashes. Ignore it.', show, A.stack('directories', st));
    else if (p === '..') { const g = st.pop(); A.step(g ? `".." goes up one level: pop "${g}".` : '".." at the root stays at the root.', show, A.stack('directories', st)); }
    else { st.push(p); A.step(`"${p}" is a directory name. Push it.`, show, A.stack('directories', st)); }
  });
  A.step(`Join the stack with slashes: "/${st.join('/')}".`, A.stack('directories', st), A.text('Result', '/' + st.join('/'), 'ok'));
}
A.scenario('Up and down', 'path = "/a/./b/../../c/"', () => run('/a/./b/../../c/'));
A.scenario('Three dots is a name', 'path = "/.../a/../b//c/"', () => run('/.../a/../b//c/'));
""",
        ),
    ],
)
