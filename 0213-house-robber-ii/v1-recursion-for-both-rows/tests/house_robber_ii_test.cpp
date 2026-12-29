#include "../src/house_robber_ii.hpp"

#include "check.hpp"

static HouseRobberII solution;

TEST(examples) {
    expectEqual(3, solution.rob({2, 3, 2}));
    expectEqual(4, solution.rob({1, 2, 3, 1}));
    expectEqual(3, solution.rob({1, 2, 3}));
    expectEqual(5, solution.rob({5}));
}
