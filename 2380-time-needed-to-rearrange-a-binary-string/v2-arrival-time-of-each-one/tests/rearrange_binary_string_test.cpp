#include "../src/rearrange_binary_string.hpp"

#include "check.hpp"

static RearrangeBinaryString solution;

TEST(examples) {
    expectEqual(4, solution.secondsToRemoveOccurrences("0110101"));
    expectEqual(0, solution.secondsToRemoveOccurrences("11100"));
    expectEqual(3, solution.secondsToRemoveOccurrences("0001"));
    expectEqual(3, solution.secondsToRemoveOccurrences("0111"));
}
