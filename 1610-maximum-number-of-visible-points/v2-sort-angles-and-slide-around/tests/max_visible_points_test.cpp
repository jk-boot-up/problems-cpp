#include "../src/max_visible_points.hpp"

#include "check.hpp"

static MaxVisiblePoints solution;

TEST(examples) {
    expectEqual(3, solution.visiblePoints({{2, 1}, {2, 2}, {3, 3}}, 90, {1, 1}));
    expectEqual(4, solution.visiblePoints({{2, 1}, {2, 2}, {3, 4}, {1, 1}}, 90, {1, 1}));
    expectEqual(1, solution.visiblePoints({{1, 0}, {2, 1}}, 13, {1, 1}));
    expectEqual(2, solution.visiblePoints({{0, 1}, {0, 0}}, 60, {1, 1}));
}
