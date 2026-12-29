#include "../src/maximum_sum_one_deletion.hpp"

#include "check.hpp"

static MaximumSumOneDeletion solution;

TEST(examples) {
    expectEqual(4, solution.maximumSum({1, -2, 0, 3}));
    expectEqual(3, solution.maximumSum({1, -2, -2, 3}));
    expectEqual(-1, solution.maximumSum({-1, -1, -1, -1}));
    expectEqual(-5, solution.maximumSum({-5}));
    expectEqual(12, solution.maximumSum({4, -9, 8, -1}));
}
