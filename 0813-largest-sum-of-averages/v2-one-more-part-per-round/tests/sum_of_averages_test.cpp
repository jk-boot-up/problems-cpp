#include "../src/sum_of_averages.hpp"

#include "check.hpp"

static SumOfAverages solution;

TEST(examples) {
    expectNear(20.0, solution.largestSumOfAverages({9, 1, 2, 3, 9}, 3), 1e-6);
    expectNear(20.5, solution.largestSumOfAverages({1, 2, 3, 4, 5, 6, 7}, 4), 1e-6);
    expectNear(4.0, solution.largestSumOfAverages({4}, 1), 1e-6);
}
