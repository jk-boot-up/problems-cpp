#include "../src/reordered_power_of_two.hpp"

#include "check.hpp"

static ReorderedPowerOfTwo solution;

TEST(examples) {
    expectTrue(solution.reorderedPowerOf2(1));
    expectFalse(solution.reorderedPowerOf2(10));
    expectTrue(solution.reorderedPowerOf2(61));
    expectTrue(solution.reorderedPowerOf2(821));
    expectFalse(solution.reorderedPowerOf2(1000000000));
}
