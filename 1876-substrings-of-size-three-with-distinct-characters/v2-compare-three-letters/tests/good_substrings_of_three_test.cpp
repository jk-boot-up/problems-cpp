#include "../src/good_substrings_of_three.hpp"

#include "check.hpp"

static GoodSubstringsOfThree solution;

TEST(examples) {
    expectEqual(1, solution.countGoodSubstrings("xyzzaz"));
    expectEqual(4, solution.countGoodSubstrings("aababcabc"));
    expectEqual(0, solution.countGoodSubstrings("ab"));
}
