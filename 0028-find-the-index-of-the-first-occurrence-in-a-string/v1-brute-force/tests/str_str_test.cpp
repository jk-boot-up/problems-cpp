#include "../src/str_str.hpp"

#include <string>

#include "check.hpp"

static StrStr solution;

static void finds(const std::string& haystack, const std::string& needle, int expected) {
    expectEqual(expected, solution.strStr(haystack, needle));
}

TEST(findsTable) {
    finds("sadbutsad", "sad", 0);
    finds("leetcode", "leeto", -1);
    finds("aaaaab", "aab", 3);
    finds("abc", "c", 2);
    finds("mississippi", "issip", 4);
}
