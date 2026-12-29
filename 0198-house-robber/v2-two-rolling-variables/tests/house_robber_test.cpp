#include "../src/house_robber.hpp"

#include "check.hpp"

static HouseRobber solution;

TEST(examples) {
    expectEqual(4, solution.rob({1, 2, 3, 1}));
    expectEqual(12, solution.rob({2, 7, 9, 3, 1}));
}

TEST(skipTwo) { expectEqual(4, solution.rob({2, 1, 1, 2})); }

TEST(single) { expectEqual(5, solution.rob({5})); }
