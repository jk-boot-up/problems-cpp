#include "../src/sum_divisible_by_p.hpp"

#include "check.hpp"

static SumDivisibleByP solution;

TEST(examples) {
    expectEqual(1, solution.minSubarray({3, 1, 4, 2}, 6));
    expectEqual(2, solution.minSubarray({6, 3, 5, 2}, 9));
    expectEqual(0, solution.minSubarray({1, 2, 3}, 3));
    expectEqual(-1, solution.minSubarray({1, 2, 3}, 7));
    expectEqual(0, solution.minSubarray({1000000000, 1000000000, 1000000000}, 3));
}
