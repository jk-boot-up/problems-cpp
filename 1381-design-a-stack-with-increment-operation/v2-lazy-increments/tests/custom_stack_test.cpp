#include "../src/custom_stack.hpp"

#include "check.hpp"

TEST(example) {
    CustomStack s(3);
    s.push(1);
    s.push(2);
    expectEqual(2, s.pop());
    s.push(2);
    s.push(3);
    s.push(4);
    s.increment(5, 100);
    s.increment(2, 100);
    expectEqual(103, s.pop());
    expectEqual(202, s.pop());
    expectEqual(201, s.pop());
    expectEqual(-1, s.pop());
}

TEST(incrementOnEmptyAndReuse) {
    CustomStack s(2);
    s.increment(3, 5);
    s.push(1);
    s.increment(1, 10);
    expectEqual(11, s.pop());
    s.push(7);
    expectEqual(7, s.pop());
}
