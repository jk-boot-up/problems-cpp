#include "../src/nice_subarrays.hpp"

#include "check.hpp"

static NiceSubarrays solution;

TEST(examples) {
    expectEqual(2, solution.numberOfSubarrays({1, 1, 2, 1, 1}, 3));
    expectEqual(0, solution.numberOfSubarrays({2, 4, 6}, 1));
    expectEqual(16, solution.numberOfSubarrays({2, 2, 2, 1, 2, 2, 1, 2, 2, 2}, 2));
    expectEqual(3, solution.numberOfSubarrays({1, 3, 5}, 1));
}
