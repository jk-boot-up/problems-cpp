#include "../src/palindrome_from_words.hpp"

#include "check.hpp"

static PalindromeFromWords solution;

TEST(examples) {
    expectEqual(6, solution.longestPalindrome({"lc", "cl", "gg"}));
    expectEqual(8, solution.longestPalindrome({"ab", "ty", "yt", "lc", "cl", "ab"}));
    expectEqual(2, solution.longestPalindrome({"cc", "ll", "xx"}));
    expectEqual(6, solution.longestPalindrome({"aa", "aa", "aa"}));
    expectEqual(0, solution.longestPalindrome({"ab", "ab"}));
}
