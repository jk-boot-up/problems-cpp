#include "../src/next_greater_element_ii.hpp"

#include "check.hpp"

static NextGreaterElementII solution;

TEST(examples) {
    expectEqual({2, -1, 2}, solution.nextGreaterElements({1, 2, 1}));
    expectEqual({2, 3, 4, -1, 4}, solution.nextGreaterElements({1, 2, 3, 4, 3}));
}
