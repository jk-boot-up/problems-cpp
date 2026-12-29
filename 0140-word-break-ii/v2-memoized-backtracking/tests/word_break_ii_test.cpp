#include "../src/word_break_ii.hpp"

#include <set>
#include <string>

#include "check.hpp"

TEST(examples) {
    expectEqual(std::set<std::string>{"cats and dog", "cat sand dog"},
                asSet(WordBreakII().wordBreak("catsanddog", {"cat", "cats", "and", "sand", "dog"})));
    expectEqual(std::set<std::string>{"pine apple pen apple", "pineapple pen apple", "pine applepen apple"},
                asSet(WordBreakII().wordBreak("pineapplepenapple", {"apple", "pen", "applepen", "pine", "pineapple"})));
    expectEqual({}, WordBreakII().wordBreak("catsandog", {"cats", "dog", "sand", "and", "cat"}));
}
