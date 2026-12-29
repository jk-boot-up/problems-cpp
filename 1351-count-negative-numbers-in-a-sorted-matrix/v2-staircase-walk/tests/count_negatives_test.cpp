#include "../src/count_negatives.hpp"

#include "check.hpp"

static CountNegatives solution;

TEST(examples) {
    expectEqual(8, solution.countNegatives({{4, 3, 2, -1}, {3, 2, 1, -1}, {1, 1, -1, -2}, {-1, -1, -2, -3}}));
    expectEqual(0, solution.countNegatives({{3, 2}, {1, 0}}));
    expectEqual(1, solution.countNegatives({{-1}}));
    expectEqual(3, solution.countNegatives({{5, 1, 0}, {-5, -5, -5}}));
}
