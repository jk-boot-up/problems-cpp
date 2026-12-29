"""284. Peeking Iterator"""

PROBLEM = dict(
    num=284,
    slug='peeking-iterator',
    title='Peeking Iterator',
    diff='Medium',
    topic='Design',
    spec=r"""
Wrap an `Iterator` in a `PeekingIterator` that also supports `peek()`, which returns the next element **without** advancing.

* `PeekingIterator(Iterator it)`
* `int next()`, `bool hasNext()`, `int peek()`

**Example**
```
iterator over [1,2,3]
next() → 1, peek() → 2, next() → 2, next() → 3, hasNext() → false
```

**Constraints**
* `1 <= length <= 1000`; `next` and `peek` are only called when an element remains
""",
    test=r"""
TEST(example) {
    PeekingIterator it(Iterator({1, 2, 3}));
    expectEqual(1, it.next());
    expectEqual(2, it.peek());
    expectEqual(2, it.peek());
    expectEqual(2, it.next());
    expectEqual(3, it.next());
    expectFalse(it.hasNext());
    expectThrows([&] { it.next(); });
}

TEST(peekFirstAndEmpty) {
    PeekingIterator it(Iterator({7}));
    expectTrue(it.hasNext());
    expectEqual(7, it.peek());
    expectEqual(7, it.next());
    expectFalse(it.hasNext());
    expectFalse(PeekingIterator(Iterator({})).hasNext());
}
""",
    versions=[
        dict(
            name='Copy everything',
            idea='Read all elements into a list and remember a position.',
            approach=r"""
**Random access.** In a list, `peek` is just a look at the current position. But all elements are read in advance, which is impossible for endless iterators and wasteful if only a few elements are used.

* Time: **O(n)** — for the constructor; O(1) for the other operations.
* Space: **O(n)** — the copy.
""",
            code=r"""
/** The plain iterator that LeetCode provides: it can only move forward. */
class Iterator {
    std::vector<int> nums;
    std::size_t at = 0;

public:
    explicit Iterator(std::vector<int> nums) : nums(std::move(nums)) {}

    int next() { return nums.at(at++); }

    bool hasNext() const { return at < nums.size(); }
};

class PeekingIterator {
    std::vector<int> values;
    int position = 0;

public:
    explicit PeekingIterator(Iterator iterator) {
        while (iterator.hasNext()) values.push_back(iterator.next());
    }

    int peek() const {
        if (!hasNext()) throw std::out_of_range("no more elements");
        return values[position];
    }

    int next() {
        int value = peek();
        ++position;
        return value;
    }

    bool hasNext() const { return position < std::ssize(values); }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(a, O) {
  let p = 0; const V = (h = 'cur') => [A.arr('values', a, { hl: p < a.length ? { [p]: h } : {} }), A.vars({ position: p })]; A.step('Copy all elements.', V()); for (const o of O) { if (o === 'hasNext') { A.step(`hasNext(): ${p < a.length}.`, V(), A.text('Returned', p < a.length, p < a.length ? 'ok' : 'bad')); continue; } const x = a[p]; if (o === 'next') { A.step(`next() reads ${x}.`, V('ok'), A.text('Returned', x, 'ok')); p++; A.step('Move on by one place.', V()); } else A.step(`peek() reads ${x} and does not move.`, V('ok'), A.text('Returned', x, 'ok')); }
}
A.scenario('Three elements', '[1,2,3]', () => run([1, 2, 3], ['next', 'peek', 'next', 'next', 'hasNext']));
""",
        ),
        dict(
            name='Cache the next element',
            idea='Read one element ahead and keep it in a field; peek returns it, next hands it over and reads the next one.',
            approach=r"""
**One element of look-ahead.** In the constructor, pull the first element (if any) into `ahead`. `peek` returns `ahead`. `next` returns
`ahead` and refills it from the inner iterator. `ahead` is a `std::optional`, which is empty when nothing is left.

* Time: **O(1)** — per call.
* Space: **O(1)** — one cached element.
""",
            code=r"""
/** The plain iterator that LeetCode provides: it can only move forward. */
class Iterator {
    std::vector<int> nums;
    std::size_t at = 0;

public:
    explicit Iterator(std::vector<int> nums) : nums(std::move(nums)) {}

    int next() { return nums.at(at++); }

    bool hasNext() const { return at < nums.size(); }
};

class PeekingIterator {
    Iterator inner;
    std::optional<int> ahead;  // the next element, already taken from inner

public:
    explicit PeekingIterator(const Iterator& iterator) : inner(iterator) { advance(); }

    int peek() const {
        if (!ahead) throw std::out_of_range("no more elements");
        return *ahead;
    }

    int next() {
        int v = peek();
        advance();
        return v;
    }

    bool hasNext() const { return ahead.has_value(); }

private:
    void advance() {
        if (inner.hasNext()) ahead = inner.next();
        else ahead.reset();
    }
};
""",
            trace=r"""
function run(vals, ops) {
  let pos = 0, ahead = vals[0], has = vals.length > 0; pos = has ? 1 : 0;
  const view = () => A.arr('inner iterator', vals, { hl: Object.fromEntries(vals.map((_, i) => [i, i < pos - (has ? 1 : 0) ? 'dim' : i === pos - 1 && has ? 'cur' : ''])) });
  A.step(`The constructor reads one element ahead: ahead = ${ahead}.`, view(), A.vars({ ahead, hasAhead: has }));
  ops.forEach(op => {
    if (op === 'peek') A.step(`peek() returns the cached ${ahead} and does not move.`, view(), A.vars({ ahead, hasAhead: has }), A.text('Returned', ahead, 'ok'));
    else if (op === 'next') { const v = ahead; has = pos < vals.length; ahead = has ? vals[pos] : null; pos++; A.step(`next() hands over ${v} and reads the next one: ahead = ${ahead === null ? 'none' : ahead}.`, view(), A.vars({ ahead: ahead === null ? '—' : ahead, hasAhead: has }), A.text('Returned', v, 'ok')); }
    else A.step(`hasNext() is ${has}: ${has ? 'an element is cached' : 'nothing is cached'}.`, view(), A.vars({ hasAhead: has }), A.text('Returned', String(has), has ? 'ok' : 'bad'));
  });
}
A.scenario('Example', '[1,2,3]', () => run([1, 2, 3], ['next', 'peek', 'next', 'next', 'hasNext']));
""",
        ),
    ],
)
