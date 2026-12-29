#include "../src/minimum_bag_limit.hpp"

#include "check.hpp"

static MinimumBagLimit solution;

TEST(examples) {
    expectEqual(3, solution.minimumSize({9}, 2));
    expectEqual(2, solution.minimumSize({2, 4, 8, 2}, 4));
    expectEqual(7, solution.minimumSize({7, 17}, 2));
    expectEqual(500000000, solution.minimumSize({1000000000, 1000000000}, 2));
}
