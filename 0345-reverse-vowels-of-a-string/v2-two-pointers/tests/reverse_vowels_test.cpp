#include "../src/reverse_vowels.hpp"

#include <string>

#include "check.hpp"

static ReverseVowels solution;

static void reverses(const std::string& s, const std::string& expected) {
    expectEqual(expected, solution.reverseVowels(s));
}

TEST(reversesTable) {
    reverses("IceCreAm", "AceCreIm");
    reverses("leetcode", "leotcede");
    reverses("xyz", "xyz");
}
