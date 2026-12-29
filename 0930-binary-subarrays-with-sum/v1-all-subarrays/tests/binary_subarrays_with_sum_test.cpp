#include "../src/binary_subarrays_with_sum.hpp"

#include "check.hpp"

static BinarySubarraysWithSum solution;

TEST(examples) {
    expectEqual(4, solution.numSubarraysWithSum({1, 0, 1, 0, 1}, 2));
    expectEqual(15, solution.numSubarraysWithSum({0, 0, 0, 0, 0}, 0));
    expectEqual(0, solution.numSubarraysWithSum({0, 0}, 1));
    expectEqual(4, solution.numSubarraysWithSum({0, 1, 0, 0}, 0));
}
