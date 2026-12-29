#include "../src/palindrome_pairs.hpp"

#include <algorithm>
#include <string>
#include <vector>

#include "check.hpp"

static PalindromePairs solution;

static std::vector<std::vector<int>> solve(const std::vector<std::string>& words) {
    std::vector<std::vector<int>> out = solution.palindromePairs(words);
    std::sort(out.begin(), out.end());
    return out;
}

TEST(examples) {
    expectEqual({{0, 1}, {1, 0}, {2, 4}, {3, 2}}, solve({"abcd", "dcba", "lls", "s", "sssll"}));
    expectEqual({{0, 1}, {1, 0}}, solve({"bat", "tab", "cat"}));
    expectEqual({{0, 1}, {1, 0}}, solve({"a", ""}));
    expectEqual({}, solve({"abc", "abd"}));
}
