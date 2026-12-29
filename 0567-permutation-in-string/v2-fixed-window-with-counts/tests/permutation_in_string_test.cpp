#include "../src/permutation_in_string.hpp"

#include <string>

#include "check.hpp"

static PermutationInString solution;

static void checks(const std::string& s1, const std::string& s2, bool expected) {
    expectEqual(expected, solution.checkInclusion(s1, s2));
}

TEST(checksTable) {
    checks("ab", "eidbaooo", true);
    checks("ab", "eidboaoo", false);
    checks("adc", "dcda", true);
    checks("abc", "ab", false);
}
