#include "../src/min_stack.hpp"

#include "check.hpp"

TEST(example) {
    MinStack s;
    s.push(-2);
    s.push(0);
    s.push(-3);
    expectEqual(-3, s.getMin());
    s.pop();
    expectEqual(0, s.top());
    expectEqual(-2, s.getMin());
}

TEST(duplicatesOfMinimum) {
    MinStack s;
    s.push(1);
    s.push(1);
    s.pop();
    expectEqual(1, s.getMin());
}
