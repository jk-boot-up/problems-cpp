#include "../src/word_pattern.hpp"

#include <string>

#include "check.hpp"

static WordPattern solution;

static void checks(const std::string& pattern, const std::string& s, bool expected) {
    expectEqual(expected, solution.wordPattern(pattern, s));
}

TEST(checksTable) {
    checks("abba", "dog cat cat dog", true);
    checks("abba", "dog cat cat fish", false);
    checks("aaaa", "dog cat cat dog", false);
    checks("abba", "dog dog dog dog", false);
    checks("ab", "dog", false);
}
