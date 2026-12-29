#include "../src/maximum_ascending_sum.hpp"

#include "check.hpp"

static MaximumAscendingSum solution;

TEST(examples) {
    expectEqual(65, solution.maxAscendingSum({10, 20, 30, 5, 10, 50}));
    expectEqual(150, solution.maxAscendingSum({10, 20, 30, 40, 50}));
    expectEqual(33, solution.maxAscendingSum({12, 17, 15, 13, 10, 11, 12}));
    expectEqual(3, solution.maxAscendingSum({3, 3, 3}));
}
