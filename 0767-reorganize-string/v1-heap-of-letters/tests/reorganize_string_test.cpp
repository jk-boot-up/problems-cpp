#include "../src/reorganize_string.hpp"

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

#include "check.hpp"

static ReorganizeString solution;

static void assertValid(const std::string& input, const std::string& out) {
    expectEqual(static_cast<int>(input.size()), std::ssize(out));
    std::string a = input;
    std::string b = out;
    std::sort(a.begin(), a.end());
    std::sort(b.begin(), b.end());
    expectEqual(a, b);
    for (int i = 1; i < std::ssize(out); ++i) expectTrue(out[i - 1] != out[i]);
}

TEST(possible) {
    for (const std::string& s :
         std::vector<std::string>{"aab", "a", "ab", "aabb", "vvvlo", "bfrbs", "aaabbbccc", "zzzzaaabc", "abbabbaaab"})
        assertValid(s, solution.reorganizeString(s));
}

TEST(impossible) {
    expectEqual("", solution.reorganizeString("aaab"));
    expectEqual("", solution.reorganizeString("aa"));
}
