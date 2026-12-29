#include "../src/delete_operation_two_strings.hpp"

#include <string>

#include "check.hpp"

static DeleteOperationTwoStrings solution;

static void deletions(const std::string& a, const std::string& b, int expected) {
    expectEqual(expected, solution.minDistance(a, b));
}

TEST(deletionsTable) {
    deletions("sea", "eat", 2);
    deletions("leetcode", "etco", 4);
    deletions("a", "a", 0);
    deletions("abc", "def", 6);
    deletions("abcde", "ace", 2);
}
