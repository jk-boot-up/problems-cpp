#include "../src/next_greater_element_iii.hpp"

#include "check.hpp"

static NextGreaterElementIII solution;

static void next(int n, int expected) { expectEqual(expected, solution.nextGreaterElement(n)); }

TEST(nextTable) {
    next(12, 21);
    next(21, -1);
    next(2147483486, -1);
    next(230241, 230412);
    next(1999999999, -1);
}
