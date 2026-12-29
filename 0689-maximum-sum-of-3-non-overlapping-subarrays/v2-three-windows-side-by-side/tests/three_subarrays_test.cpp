#include "../src/three_subarrays.hpp"

#include "check.hpp"

static ThreeSubarrays solution;

TEST(examples) {
    expectEqual({0, 3, 5}, solution.maxSumOfThreeSubarrays({1, 2, 1, 2, 6, 7, 5, 1}, 2));
    expectEqual({0, 2, 4}, solution.maxSumOfThreeSubarrays({1, 2, 1, 2, 1, 2, 1, 2, 1}, 2));
    expectEqual({1, 3, 4}, solution.maxSumOfThreeSubarrays({1, 9, 2, 8, 7}, 1));
}
