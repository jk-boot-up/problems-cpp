#include "../src/minimum_area_rectangle.hpp"

#include "check.hpp"

static MinimumAreaRectangle solution;

TEST(examples) {
    expectEqual(4, solution.minAreaRect({{1, 1}, {1, 3}, {3, 1}, {3, 3}, {2, 2}}));
    expectEqual(2, solution.minAreaRect({{1, 1}, {1, 3}, {3, 1}, {3, 3}, {4, 1}, {4, 3}}));
    expectEqual(0, solution.minAreaRect({{0, 0}, {1, 1}, {2, 2}}));
    expectEqual(1600000000, solution.minAreaRect({{0, 0}, {0, 40000}, {40000, 0}, {40000, 40000}}));
}
