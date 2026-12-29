#include "../src/max_points_on_a_line.hpp"

#include "check.hpp"

static MaxPointsOnALine solution;

TEST(diagonal) { expectEqual(3, solution.maxPoints({{1, 1}, {2, 2}, {3, 3}})); }

TEST(mixed) { expectEqual(4, solution.maxPoints({{1, 1}, {3, 2}, {5, 3}, {4, 1}, {2, 3}, {1, 4}})); }

TEST(verticalAndSingle) {
    expectEqual(3, solution.maxPoints({{0, 0}, {0, 5}, {0, -3}, {1, 1}}));
    expectEqual(1, solution.maxPoints({{7, 7}}));
}
