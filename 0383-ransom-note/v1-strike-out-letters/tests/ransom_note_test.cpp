#include "../src/ransom_note.hpp"

#include <string>

#include "check.hpp"

static RansomNote solution;

static void checks(const std::string& note, const std::string& magazine, bool expected) {
    expectEqual(expected, solution.canConstruct(note, magazine));
}

TEST(checksTable) {
    checks("a", "b", false);
    checks("aa", "ab", false);
    checks("aa", "aab", true);
    checks("abc", "cbaxyz", true);
}
