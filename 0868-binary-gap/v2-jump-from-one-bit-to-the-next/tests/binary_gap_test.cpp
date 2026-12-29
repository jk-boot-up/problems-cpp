#include "../src/binary_gap.hpp"

#include "check.hpp"

static BinaryGap solution;

TEST(examples) {
    expectEqual(2, solution.binaryGap(22));
    expectEqual(0, solution.binaryGap(8));
    expectEqual(2, solution.binaryGap(5));
    expectEqual(1, solution.binaryGap(6));
}
