#include "../src/longest_vowels_in_order.hpp"

#include "check.hpp"

static LongestVowelsInOrder solution;

TEST(examples) {
    expectEqual(13, solution.longestBeautifulSubstring("aeiaaioaaaaeiiiiouuuooaauuaeiu"));
    expectEqual(5, solution.longestBeautifulSubstring("aeeeiiiioooauuuaeiou"));
    expectEqual(0, solution.longestBeautifulSubstring("a"));
    expectEqual(0, solution.longestBeautifulSubstring("eiou"));
}
