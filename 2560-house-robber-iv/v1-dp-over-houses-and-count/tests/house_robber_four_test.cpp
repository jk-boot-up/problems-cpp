#include "../src/house_robber_four.hpp"

#include "check.hpp"

static HouseRobberFour solution;

TEST(examples) {
    expectEqual(5, solution.minCapability({2, 3, 5, 9}, 2));
    expectEqual(2, solution.minCapability({2, 7, 9, 3, 1}, 2));
    expectEqual(9, solution.minCapability({9, 9, 9}, 1));
    expectEqual(4, solution.minCapability({4, 1, 3, 1, 2}, 3));
}
