#include "../src/minimize_max_pair_sum.hpp"

#include "check.hpp"

static MinimizeMaxPairSum solution;

TEST(examples) {
    expectEqual(7, solution.minPairSum({3, 5, 2, 3}));
    expectEqual(8, solution.minPairSum({3, 5, 4, 2, 4, 6}));
    expectEqual(2, solution.minPairSum({1, 1}));
}
