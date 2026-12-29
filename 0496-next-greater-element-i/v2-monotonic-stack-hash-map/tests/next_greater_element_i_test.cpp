#include "../src/next_greater_element_i.hpp"

#include "check.hpp"

static NextGreaterElementI solution;

TEST(examples) {
    expectEqual({-1, 3, -1}, solution.nextGreaterElement({4, 1, 2}, {1, 3, 4, 2}));
    expectEqual({3, -1}, solution.nextGreaterElement({2, 4}, {1, 2, 3, 4}));
}
