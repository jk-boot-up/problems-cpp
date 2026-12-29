#include "../src/alternating_binary_string.hpp"

#include "check.hpp"

static AlternatingBinaryString solution;

TEST(examples) {
    expectEqual(1, solution.minOperations("0100"));
    expectEqual(0, solution.minOperations("10"));
    expectEqual(2, solution.minOperations("1111"));
}
