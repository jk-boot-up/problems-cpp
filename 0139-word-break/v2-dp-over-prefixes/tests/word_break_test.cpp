#include "../src/word_break.hpp"

#include <string>

#include "check.hpp"

static WordBreak solution;

TEST(examples) {
    expectTrue(solution.wordBreak("leetcode", {"leet", "code"}));
    expectTrue(solution.wordBreak("applepenapple", {"apple", "pen"}));
    expectFalse(solution.wordBreak("catsandog", {"cats", "dog", "sand", "and", "cat"}));
}

TEST(longRepeated) { expectFalse(solution.wordBreak(std::string(150, 'a') + "b", {"a", "aa", "aaa", "aaaa"})); }
