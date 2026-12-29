#include "../src/letter_case_permutation.hpp"

#include <algorithm>
#include <string>
#include <vector>

#include "check.hpp"

static LetterCasePermutation solution;

static void check(const std::string& s, std::vector<std::string> expected) {
    std::vector<std::string> out = solution.letterCasePermutation(s);
    std::sort(out.begin(), out.end());
    std::sort(expected.begin(), expected.end());
    expectEqual(expected, out);
}

TEST(examples) {
    check("a1b2", {"a1b2", "a1B2", "A1b2", "A1B2"});
    check("3z4", {"3z4", "3Z4"});
    check("12", {"12"});
    check("C", {"c", "C"});
}
