#include "../src/find_all_anagrams.hpp"

#include "check.hpp"

static FindAllAnagrams solution;

TEST(examples) {
    expectEqual({0, 6}, solution.findAnagrams("cbaebabacd", "abc"));
    expectEqual({0, 1, 2}, solution.findAnagrams("abab", "ab"));
    expectEqual({}, solution.findAnagrams("a", "ab"));
}
