#include "../src/valid_anagram.hpp"

#include <string>

#include "check.hpp"

static ValidAnagram solution;

static void checks(const std::string& s, const std::string& t, bool expected) {
    expectEqual(expected, solution.isAnagram(s, t));
}

TEST(checksTable) {
    checks("anagram", "nagaram", true);
    checks("rat", "car", false);
    checks("a", "ab", false);
    checks("listen", "silent", true);
}
