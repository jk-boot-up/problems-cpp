#include "../src/maximum_path_score.hpp"

#include "check.hpp"

static MaximumPathScore solution;

TEST(examples) {
    expectEqual(30, solution.maxSum({2, 4, 5, 8, 10}, {4, 6, 8, 9}));
    expectEqual(109, solution.maxSum({1, 3, 5, 7, 9}, {3, 5, 100}));
    expectEqual(40, solution.maxSum({1, 2, 3, 4, 5}, {6, 7, 8, 9, 10}));
}
