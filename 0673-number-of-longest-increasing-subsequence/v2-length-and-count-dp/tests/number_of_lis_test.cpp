#include "../src/number_of_lis.hpp"

#include "check.hpp"

static NumberOfLIS solution;

TEST(examples) {
    expectEqual(2, solution.findNumberOfLIS({1, 3, 5, 4, 7}));
    expectEqual(5, solution.findNumberOfLIS({2, 2, 2, 2, 2}));
    expectEqual(3, solution.findNumberOfLIS({1, 2, 4, 3, 5, 4, 7, 2}));
    expectEqual(1, solution.findNumberOfLIS({7}));
}
