#include "../src/shortest_supersequence.hpp"

#include <iterator>
#include <string>

#include "check.hpp"

static ShortestSupersequence solution;

static bool contains(const std::string& s, const std::string& part) {
    int i = 0;
    for (char c : s) {
        if (i < std::ssize(part) && part[i] == c) ++i;
    }
    return i == std::ssize(part);
}

static void check(int length, const std::string& a, const std::string& b) {
    std::string s = solution.shortestCommonSupersequence(a, b);
    expectEqual(length, std::ssize(s));
    expectTrue(contains(s, a) && contains(s, b));
}

TEST(examples) {
    check(5, "abac", "cab");
    check(8, "aaaaaaaa", "aaaaaaaa");
    check(6, "abc", "xyz");
    check(7, "banana", "ananas");
}
