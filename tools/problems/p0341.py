"""341. Flatten Nested List Iterator"""

PROBLEM = dict(
    num=341,
    slug='flatten-nested-list-iterator',
    title='Flatten Nested List Iterator',
    diff='Medium',
    topic='Stack',
    spec=r"""
A nested list holds integers or other nested lists. Implement an iterator over all of its integers, in order.

* `NestedIterator(List<NestedInteger> nestedList)`
* `int next()`, `bool hasNext()`

`NestedInteger` (provided in this project) has `isInteger()`, `getInteger()` and `getList()`.

**Example**
```
[[1,1],2,[1,1]] → 1,1,2,1,1
[1,[4,[6]]]     → 1,4,6
[[],[[]]]       → (nothing)
```

**Constraints**
* Up to 500 elements; integers in `[-10^6, 10^6]`
""",
    test=r"""
static NestedInteger i(int value) { return NestedInteger::of(value); }

static NestedInteger l(std::vector<NestedInteger> items) { return NestedInteger::list(std::move(items)); }

static std::vector<int> drain(const std::vector<NestedInteger>& input) {
    NestedIterator it(input);
    std::vector<int> out;
    while (it.hasNext()) out.push_back(it.next());
    return out;
}

TEST(examples) {
    expectEqual({1, 1, 2, 1, 1}, drain({l({i(1), i(1)}), i(2), l({i(1), i(1)})}));
    expectEqual({1, 4, 6}, drain({i(1), l({i(4), l({i(6)})})}));
    expectEqual({}, drain({l({}), l({l({})})}));
    expectEqual({0, -3}, drain({l({l({l({i(0)})})}), l({}), i(-3)}));
}
""",
    versions=[
        dict(
            name='Flatten up front',
            idea='Recursively copy every integer into a plain list in the constructor, then iterate over it.',
            approach=r"""
**Eager flattening.** A recursive walk appends integers to a list; `next` and `hasNext` are an index into it. Simple, but it does all the
work and stores every integer before the first `next`.

* Time: **O(N)** — in the constructor, then O(1) per call.
* Space: **O(N)** — the flattened copy.
""",
            code=r"""
/** Given by LeetCode: either one integer or a list of nested integers. */
class NestedInteger {
    std::optional<int> value;
    std::vector<NestedInteger> items;

public:
    static NestedInteger of(int value) {
        NestedInteger n;
        n.value = value;
        return n;
    }

    static NestedInteger list(std::vector<NestedInteger> items) {
        NestedInteger n;
        n.items = std::move(items);
        return n;
    }

    bool isInteger() const { return value.has_value(); }

    int getInteger() const { return *value; }

    const std::vector<NestedInteger>& getList() const { return items; }
};

class NestedIterator {
    std::vector<int> flat;
    int pos = 0;

public:
    explicit NestedIterator(const std::vector<NestedInteger>& nestedList) { flatten(nestedList); }

    bool hasNext() const { return pos < std::ssize(flat); }

    int next() {
        if (!hasNext()) throw std::out_of_range("no more elements");
        return flat[pos++];
    }

private:
    void flatten(const std::vector<NestedInteger>& list) {
        for (const NestedInteger& item : list) {
            if (item.isInteger()) flat.push_back(item.getInteger());
            else flatten(item.getList());
        }
    }
};
""",
            tc='1',
            sc='n',
            trace=r"""
function run(data) {
  const show = x => (Array.isArray(x) ? `[${x.map(show).join(',')}]` : String(x)), flat = [];
  A.step(`The constructor walks ${show(data)} recursively.`, A.text('Input', show(data)));
  (function walk(l, depth) { l.forEach(x => { if (Array.isArray(x)) walk(x, depth + 1); else { flat.push(x); A.step(`Found ${x} at depth ${depth}: append it.`, A.arr('flattened', flat, { hl: { [flat.length - 1]: 'ok' } })); } }); })(data, 0);
  A.step('Iteration is now just an index moving over this list.', A.arr('flattened', flat, { ptr: { 0: 'pos' } }));
}
A.scenario('Deep nesting', '[1,[4,[6]]]', () => run([1, [4, [6]]]));
""",
        ),
        dict(
            name='Lazy stack of iterators',
            idea='Keep a stack of iterators; dive into lists lazily and only stop when an integer is on top.',
            approach=r"""
**Stack of iterators.** Push an iterator (the current position and the end) over the top-level list. `hasNext` does the real work: while no integer is ready, look at the top
iterator. If it is exhausted, pop it; if its next item is a list, push that list's iterator; if it is an integer, keep it ready. Empty
lists simply get popped. `next` returns the ready integer.

* Time: **O(1)** — amortised: each item and each list is visited once over the whole iteration.
* Space: **O(d)** — one iterator per nesting level.
""",
            code=r"""
/** Given by LeetCode: either one integer or a list of nested integers. */
class NestedInteger {
    std::optional<int> value;
    std::vector<NestedInteger> items;

public:
    static NestedInteger of(int value) {
        NestedInteger n;
        n.value = value;
        return n;
    }

    static NestedInteger list(std::vector<NestedInteger> items) {
        NestedInteger n;
        n.items = std::move(items);
        return n;
    }

    bool isInteger() const { return value.has_value(); }

    int getInteger() const { return *value; }

    const std::vector<NestedInteger>& getList() const { return items; }
};

class NestedIterator {
    /** A position in one list: the item to read next, and where the list ends. */
    struct Cursor {
        const NestedInteger* at;
        const NestedInteger* end;
    };

    std::stack<Cursor> stack;
    std::optional<int> ready;

public:
    /** The list must outlive the iterator. */
    explicit NestedIterator(const std::vector<NestedInteger>& nestedList) { open(nestedList); }

    bool hasNext() {
        while (!ready && !stack.empty()) {
            Cursor& top = stack.top();
            if (top.at == top.end) {
                stack.pop();
                continue;
            }
            const NestedInteger& item = *top.at++;
            if (item.isInteger()) ready = item.getInteger();
            else open(item.getList());
        }
        return ready.has_value();
    }

    int next() {
        if (!hasNext()) throw std::out_of_range("no more elements");
        int v = *ready;
        ready.reset();
        return v;
    }

private:
    void open(const std::vector<NestedInteger>& list) { stack.push({list.data(), list.data() + list.size()}); }
};
""",
            trace=r"""
function run(data) {
  const show = x => (Array.isArray(x) ? `[${x.map(show).join(',')}]` : String(x));
  const stack = [{ list: data, i: 0 }], out = [];
  const view = () => A.stack('iterator stack (list · position)', stack.map(f => `${show(f.list)} · ${f.i}`));
  A.step(`Start with one iterator over ${show(data)}.`, view());
  while (stack.length) {
    const top = stack[stack.length - 1];
    if (top.i >= top.list.length) { stack.pop(); A.step(`${show(top.list)} is used up: pop its iterator.`, view(), A.arr('output', out)); continue; }
    const item = top.list[top.i++];
    if (Array.isArray(item)) { stack.push({ list: item, i: 0 }); A.step(`Next item is the list ${show(item)}: push an iterator into it.`, view(), A.arr('output', out)); }
    else { out.push(item); A.step(`Next item is the integer ${item}: hasNext() is true and next() returns it.`, view(), A.arr('output', out, { hl: { [out.length - 1]: 'ok' } })); }
  }
  A.step(`The stack is empty, so hasNext() is false. Output: ${out.join(', ') || 'nothing'}.`, A.arr('output', out));
}
A.scenario('Deep nesting', '[1,[4,[6]]]', () => run([1, [4, [6]]]));
A.scenario('Empty lists', '[[],[[]],3]', () => run([[], [[]], 3]));
""",
        ),
    ],
)
