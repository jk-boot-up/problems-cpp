#include "../src/counting_bits.hpp"

#include "check.hpp"

static CountingBits solution;

TEST(examples) {
    expectEqual({0, 1, 1}, solution.countBits(2));
    expectEqual({0, 1, 1, 2, 1, 2}, solution.countBits(5));
    expectEqual({0}, solution.countBits(0));
}
