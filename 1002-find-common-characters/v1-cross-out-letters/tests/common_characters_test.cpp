#include "../src/common_characters.hpp"

#include <algorithm>
#include <string>
#include <vector>

#include "check.hpp"

static CommonCharacters solution;

static void check(const std::vector<std::string>& words, const std::vector<std::string>& expected) {
    std::vector<std::string> out = solution.commonChars(words);
    std::sort(out.begin(), out.end());
    expectEqual(expected, out);
}

TEST(examples) {
    check(std::vector<std::string>{"bella", "label", "roller"}, {"e", "l", "l"});
    check(std::vector<std::string>{"cool", "lock", "cook"}, {"c", "o"});
    check(std::vector<std::string>{"a", "b"}, {});
    check(std::vector<std::string>{"aab"}, {"a", "a", "b"});
}
