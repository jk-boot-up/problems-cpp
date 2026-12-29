#include "../src/palindrome_paths.hpp"

#include "check.hpp"

static PalindromePaths solution;

TEST(examples) {
    expectEqual(8LL, solution.countPalindromePaths({-1, 0, 0, 1, 1, 2}, "acaabc"));
    expectEqual(10LL, solution.countPalindromePaths({-1, 0, 0, 0, 0}, "aaaaa"));
    expectEqual(0LL, solution.countPalindromePaths({-1}, "a"));
    expectEqual(2LL, solution.countPalindromePaths({-1, 2, 0}, "xba"));
}
