#include "../src/my_queue.hpp"

#include "check.hpp"

TEST(example) {
    MyQueue q;
    q.push(1);
    q.push(2);
    expectEqual(1, q.peek());
    expectEqual(1, q.pop());
    expectFalse(q.empty());
    q.push(3);
    expectEqual(2, q.pop());
    expectEqual(3, q.pop());
    expectTrue(q.empty());
}
