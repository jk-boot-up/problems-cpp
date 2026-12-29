#include "../src/subarrays_divisible_by_k.hpp"

#include "check.hpp"

static SubarraysDivisibleByK solution;

TEST(examples) {
    expectEqual(7, solution.subarraysDivByK({4, 5, 0, -2, -3, 1}, 5));
    expectEqual(0, solution.subarraysDivByK({5}, 9));
    expectEqual(2, solution.subarraysDivByK({-1, 2, 9}, 2));
    expectEqual(6, solution.subarraysDivByK({0, 0, 0}, 3));
}
