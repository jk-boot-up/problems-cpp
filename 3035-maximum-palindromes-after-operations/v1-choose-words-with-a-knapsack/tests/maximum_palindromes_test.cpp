#include "../src/maximum_palindromes.hpp"

#include "check.hpp"

static MaximumPalindromes solution;

TEST(examples) {
    expectEqual(3, solution.maxPalindromesAfterOperations({"abbb", "ba", "aa"}));
    expectEqual(2, solution.maxPalindromesAfterOperations({"abc", "ab"}));
    expectEqual(1, solution.maxPalindromesAfterOperations({"cd", "ef", "a"}));
    expectEqual(0, solution.maxPalindromesAfterOperations({"ab"}));
}
