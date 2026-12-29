#include "../src/find_center_of_star.hpp"

#include "check.hpp"

static FindCenterOfStar solution;

TEST(examples) {
    expectEqual(2, solution.findCenter({{1, 2}, {2, 3}, {4, 2}}));
    expectEqual(1, solution.findCenter({{1, 2}, {5, 1}, {1, 3}, {1, 4}}));
    expectEqual(3, solution.findCenter({{1, 3}, {3, 2}}));
}
