#include "../src/non_overlapping_palindromes.hpp"

#include "check.hpp"

static NonOverlappingPalindromes solution;

TEST(examples) {
    expectEqual(2, solution.maxPalindromes("abaccdbbd", 3));
    expectEqual(0, solution.maxPalindromes("adbcda", 2));
    expectEqual(3, solution.maxPalindromes("abc", 1));
    expectEqual(2, solution.maxPalindromes("aaaaa", 2));
}
