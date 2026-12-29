#include "../src/pascals_triangle.hpp"

#include "check.hpp"

static PascalsTriangle solution;

TEST(five) { expectEqual({{1}, {1, 1}, {1, 2, 1}, {1, 3, 3, 1}, {1, 4, 6, 4, 1}}, solution.generate(5)); }

TEST(one) { expectEqual({{1}}, solution.generate(1)); }
