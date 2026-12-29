#include "../src/my_stack.hpp"

#include "check.hpp"

TEST(example) {
    MyStack s;
    s.push(1);
    s.push(2);
    expectEqual(2, s.top());
    expectEqual(2, s.pop());
    expectFalse(s.empty());
    s.push(3);
    expectEqual(3, s.pop());
    expectEqual(1, s.pop());
    expectTrue(s.empty());
}
