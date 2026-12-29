#include "../src/peeking_iterator.hpp"

#include "check.hpp"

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
