#include "../src/smallest_repunit.hpp"

#include "check.hpp"

static SmallestRepunit solution;

TEST(examples) {
    expectEqual(1, solution.smallestRepunitDivByK(1));
    expectEqual(-1, solution.smallestRepunitDivByK(2));
    expectEqual(3, solution.smallestRepunitDivByK(3));
    expectEqual(6, solution.smallestRepunitDivByK(7));
    expectEqual(-1, solution.smallestRepunitDivByK(5));
    expectEqual(45, solution.smallestRepunitDivByK(99999));
}
