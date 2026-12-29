#include "../src/largest_odd_number.hpp"

#include "check.hpp"

static LargestOddNumber solution;

TEST(examples) {
    expectEqual("5", solution.largestOddNumber("52"));
    expectEqual("", solution.largestOddNumber("4206"));
    expectEqual("35427", solution.largestOddNumber("35427"));
}
