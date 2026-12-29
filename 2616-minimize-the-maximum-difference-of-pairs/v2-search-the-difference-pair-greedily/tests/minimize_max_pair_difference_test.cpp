#include "../src/minimize_max_pair_difference.hpp"

#include "check.hpp"

static MinimizeMaxPairDifference solution;

TEST(examples) {
    expectEqual(1, solution.minimizeMax({10, 1, 2, 7, 1, 3}, 2));
    expectEqual(0, solution.minimizeMax({4, 2, 1, 2}, 1));
    expectEqual(0, solution.minimizeMax({1, 5}, 0));
    expectEqual(3, solution.minimizeMax({10, 1, 2, 7, 1, 3}, 3));
}
