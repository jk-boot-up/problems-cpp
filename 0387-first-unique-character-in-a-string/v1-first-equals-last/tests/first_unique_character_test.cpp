#include "../src/first_unique_character.hpp"

#include <string>

#include "check.hpp"

static FirstUniqueCharacter solution;

static void finds(const std::string& s, int expected) { expectEqual(expected, solution.firstUniqChar(s)); }

TEST(findsTable) {
    finds("leetcode", 0);
    finds("loveleetcode", 2);
    finds("aabb", -1);
}
