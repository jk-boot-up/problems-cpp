#include "../src/triangle.hpp"

#include "check.hpp"

static Triangle solution;

TEST(example) { expectEqual(11, solution.minimumTotal({{2}, {3, 4}, {6, 5, 7}, {4, 1, 8, 3}})); }

TEST(single) { expectEqual(-10, solution.minimumTotal({{-10}})); }
