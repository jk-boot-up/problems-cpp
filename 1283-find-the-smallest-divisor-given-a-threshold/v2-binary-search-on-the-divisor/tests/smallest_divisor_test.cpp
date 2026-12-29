#include "../src/smallest_divisor.hpp"

#include "check.hpp"

static SmallestDivisor solution;

TEST(examples) {
    expectEqual(5, solution.smallestDivisor({1, 2, 5, 9}, 6));
    expectEqual(44, solution.smallestDivisor({44, 22, 33, 11, 1}, 5));
    expectEqual(1, solution.smallestDivisor({21212, 10101, 12121}, 1'000'000));
    expectEqual(3, solution.smallestDivisor({2, 3, 5, 7, 11}, 11));
    expectEqual(1'000'000, solution.smallestDivisor({1'000'000}, 1));
}
