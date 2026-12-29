#include "../src/substrings_with_all_three.hpp"

#include "check.hpp"

static SubstringsWithAllThree solution;

TEST(examples) {
    expectEqual(10, solution.numberOfSubstrings("abcabc"));
    expectEqual(3, solution.numberOfSubstrings("aaacb"));
    expectEqual(1, solution.numberOfSubstrings("abc"));
    expectEqual(0, solution.numberOfSubstrings("aabb"));
}
