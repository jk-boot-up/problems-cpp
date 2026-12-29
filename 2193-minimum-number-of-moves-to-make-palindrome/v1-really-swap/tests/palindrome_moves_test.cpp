#include "../src/palindrome_moves.hpp"

#include "check.hpp"

static PalindromeMoves solution;

TEST(examples) {
    expectEqual(2, solution.minMovesToMakePalindrome("aabb"));
    expectEqual(2, solution.minMovesToMakePalindrome("letelt"));
    expectEqual(0, solution.minMovesToMakePalindrome("a"));
    expectEqual(4, solution.minMovesToMakePalindrome("caabb"));
    expectEqual(1, solution.minMovesToMakePalindrome("aab"));
}
