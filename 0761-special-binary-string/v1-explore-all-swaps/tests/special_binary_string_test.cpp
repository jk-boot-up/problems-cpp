#include "../src/special_binary_string.hpp"

#include "check.hpp"

static SpecialBinaryString solution;

TEST(examples) {
    expectEqual("11100100", solution.makeLargestSpecial("11011000"));
    expectEqual("10", solution.makeLargestSpecial("10"));
    expectEqual("110010", solution.makeLargestSpecial("101100"));
    expectEqual("1110010010", solution.makeLargestSpecial("1011011000"));
}
