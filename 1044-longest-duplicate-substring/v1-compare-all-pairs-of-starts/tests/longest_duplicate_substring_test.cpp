#include "../src/longest_duplicate_substring.hpp"

#include <iterator>
#include <string>

#include "check.hpp"

static LongestDuplicateSubstring solution;

TEST(examples) {
    expectEqual("ana", solution.longestDupSubstring("banana"));
    expectEqual("", solution.longestDupSubstring("abcd"));
    expectEqual("aaaa", solution.longestDupSubstring("aaaaa"));
    expectEqual("abc", solution.longestDupSubstring("abcxabcy"));
    expectEqual(299, std::ssize(solution.longestDupSubstring(std::string(300, 'a'))));
}
