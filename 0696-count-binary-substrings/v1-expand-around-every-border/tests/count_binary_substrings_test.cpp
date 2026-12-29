#include "../src/count_binary_substrings.hpp"

#include "check.hpp"

static CountBinarySubstrings solution;

TEST(examples) {
    expectEqual(6, solution.countBinarySubstrings("00110011"));
    expectEqual(4, solution.countBinarySubstrings("10101"));
    expectEqual(0, solution.countBinarySubstrings("000"));
    expectEqual(3, solution.countBinarySubstrings("00011111"));
}
