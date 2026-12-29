#include "../src/subarrays_above_average.hpp"

#include "check.hpp"

static SubarraysAboveAverage solution;

TEST(examples) {
    expectEqual(3, solution.numOfSubarrays({2, 2, 2, 2, 5, 5, 5, 8}, 3, 4));
    expectEqual(6, solution.numOfSubarrays({11, 13, 17, 23, 29, 31, 7, 5, 2, 3}, 3, 5));
    expectEqual(1, solution.numOfSubarrays({7}, 1, 7));
}
