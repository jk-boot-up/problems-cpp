#include "../src/dominant_ones.hpp"

#include "check.hpp"

static DominantOnes solution;

TEST(examples) {
    expectEqual(5, solution.numberOfSubstrings("00011"));
    expectEqual(16, solution.numberOfSubstrings("101101"));
    expectEqual(0, solution.numberOfSubstrings("0"));
    expectEqual(10, solution.numberOfSubstrings("1111"));
}
