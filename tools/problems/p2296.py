"""2296. Design a Text Editor"""

PROBLEM = dict(
    num=2296,
    slug='design-a-text-editor',
    title='Design a Text Editor',
    diff='Hard',
    topic='Design',
    spec=r"""
Design a text editor with a cursor: `addText(text)` inserts at the cursor; `deleteText(k)` deletes up to `k` characters to its left and returns how many; `cursorLeft(k)` and `cursorRight(k)` move the cursor by up to `k` and return the last `min(10, len)` characters
to its left.

**Example**
```
addText("leetcode"), deleteText(4) → 4, addText("practice")
cursorRight(3) → "etpractice", cursorLeft(8) → "leet", deleteText(10) → 4
cursorLeft(2) → "", cursorRight(6) → "practi"
```

**Constraints**
* `1 <= text.length, k <= 40`, up to `2 * 10^4` calls
""",
    test=r"""
TEST(examples) {
    TextEditor e;
    e.addText("leetcode");
    expectEqual(4, e.deleteText(4));
    e.addText("practice");
    expectEqual("etpractice", e.cursorRight(3));
    expectEqual("leet", e.cursorLeft(8));
    expectEqual(4, e.deleteText(10));
    expectEqual("", e.cursorLeft(2));
    expectEqual("practi", e.cursorRight(6));
}
""",
    versions=[
        dict(
            name='One string and an index',
            idea='Keep the text in one builder and the cursor as a number.',
            approach=r"""
**Edit in place.** Inserting and deleting at the cursor shift everything to its right. Moving the cursor is only a change of the number.

* Time: **O(n)** — per insert or delete; cursor moves are O(1).
* Space: **O(n)** — the text.
""",
            code=r"""
class TextEditor {
    std::string text;
    int cursor = 0;

public:
    TextEditor() {}

    void addText(const std::string& s) {
        text.insert(cursor, s);
        cursor += std::ssize(s);
    }

    int deleteText(int k) {
        int from = std::max(0, cursor - k), deleted = cursor - from;
        text.erase(from, cursor - from);
        cursor = from;
        return deleted;
    }

    std::string cursorLeft(int k) {
        cursor = std::max(0, cursor - k);
        return text.substr(std::max(0, cursor - 10), cursor - std::max(0, cursor - 10));
    }

    std::string cursorRight(int k) {
        cursor = std::min(static_cast<int>(text.size()), cursor + k);
        return text.substr(std::max(0, cursor - 10), cursor - std::max(0, cursor - 10));
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(ops) {
  let t = '', c = 0; const V = hl => [A.chars('text', t || ' ', { hl }), A.vars({ cursor: c })]; A.step('One string, and the cursor is an index.', V({}));
  for (const [op, x] of ops) { if (op === 'add') { const sh = t.length - c; t = t.slice(0, c) + x + t.slice(c); const o = c; c += x.length; A.step(`addText("${x}"): ${sh} character${sh === 1 ? '' : 's'} after the cursor must move.`, V(Object.fromEntries([...x].map((_, i) => [o + i, 'ok'])))); } else if (op === 'del') { const f = Math.max(0, c - x), n = c - f; t = t.slice(0, f) + t.slice(c); c = f; A.step(`deleteText(${x}): removes ${n}.`, V({})); } else { c = op === 'left' ? Math.max(0, c - x) : Math.min(t.length, c + x); A.step(`cursor${op === 'left' ? 'Left' : 'Right'}(${x}): the cursor is now ${c}. Returns "${t.slice(Math.max(0, c - 10), c)}".`, V(c ? { [c - 1]: 'cur' } : {})); } }
}
A.scenario('Insert in the middle', 'fix a typo', () => run([['add', 'helo'], ['left', 1], ['add', 'l'], ['right', 5], ['add', '!'], ['del', 2]]));
""",
        ),
        dict(
            name='Two stacks around the cursor',
            idea='Text left of the cursor in one stack, text right of it in another; moving the cursor moves characters between them.',
            approach=r"""
**Cursor between two stacks.** All work happens at the cursor, which is the top of both stacks. Adding pushes to the left stack, deleting pops from it, and moving pops from one and pushes to the other. The text itself is never shifted.

* Time: **O(k)** — per call, independent of the length of the text.
* Space: **O(n)** — the text.
""",
            code=r"""
class TextEditor {
    std::string left;  // right is reversed
    std::string right;

public:
    TextEditor() {}

    void addText(const std::string& text) { left += text; }

    int deleteText(int k) {
        int n = std::min(k, static_cast<int>(left.size()));
        left.resize(std::ssize(left) - n);
        return n;
    }

    std::string cursorLeft(int k) {
        move(left, right, k);
        return tail();
    }

    std::string cursorRight(int k) {
        move(right, left, k);
        return tail();
    }

private:
    void move(std::string& from, std::string& to, int k) {
        for (; k > 0 && !from.empty(); --k) {
            to += from.back();
            from.pop_back();
        }
    }

    std::string tail() { return left.substr(std::max(0, static_cast<int>(left.size()) - 10)); }
};
""",
            trace=r"""
function run(ops) {
  let l = '', r = ''; const V = () => [A.text('text', `${l}|${r}`), A.arr('left stack (top on the right)', [...l], { noIdx: true }), A.arr('right stack (top on the left)', [...r], { noIdx: true })]; A.step('The cursor sits between two stacks.', V());
  for (const [op, x] of ops) { if (op === 'add') { l += x; A.step(`addText("${x}"): push it on the left stack.`, V()); } else if (op === 'del') { const n = Math.min(x, l.length); l = l.slice(0, l.length - n); A.step(`deleteText(${x}): pop ${n} from the left stack. Returns ${n}.`, V()); } else { const n = Math.min(x, op === 'left' ? l.length : r.length); if (op === 'left') { r = l.slice(l.length - n) + r; l = l.slice(0, l.length - n); } else { l += r.slice(0, n); r = r.slice(n); } A.step(`cursor${op === 'left' ? 'Left' : 'Right'}(${x}): move ${n} character${n === 1 ? '' : 's'} across. Returns "${l.slice(-10)}".`, V()); } }
}
A.scenario('LeetCode example', '8 calls', () => run([['add', 'leetcode'], ['del', 4], ['add', 'practice'], ['right', 3], ['left', 8], ['del', 10], ['left', 2], ['right', 6]]));
A.scenario('Insert in the middle', 'fix a typo', () => run([['add', 'helo'], ['left', 1], ['add', 'l'], ['right', 5], ['add', '!']]));
""",
        ),
    ],
)
