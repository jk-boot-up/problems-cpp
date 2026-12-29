#include "../src/first_palindrome.hpp"

#include "check.hpp"

static FirstPalindrome solution;

TEST(examples) {
    expectEqual("ada", solution.firstPalindrome({"abc", "car", "ada", "racecar", "cool"}));
    expectEqual("racecar", solution.firstPalindrome({"notapalindrome", "racecar"}));
    expectEqual("", solution.firstPalindrome({"def", "ghi"}));
    expectEqual("a", solution.firstPalindrome({"ab", "a"}));
}
