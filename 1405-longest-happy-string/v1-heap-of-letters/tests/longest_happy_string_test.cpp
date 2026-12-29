#include "../src/longest_happy_string.hpp"

#include <algorithm>
#include <iterator>
#include <string>

#include "check.hpp"

static LongestHappyString solution;

static void check(int a, int b, int c, int expectedLength) {
    std::string s = solution.longestDiverseString(a, b, c);
    expectEqual(expectedLength, std::ssize(s));
    for (const char* triple : {"aaa", "bbb", "ccc"}) expectTrue(s.find(triple) == std::string::npos);
    expectTrue(std::count(s.begin(), s.end(), 'a') <= a);
    expectTrue(std::count(s.begin(), s.end(), 'b') <= b);
    expectTrue(std::count(s.begin(), s.end(), 'c') <= c);
}

TEST(examples) {
    check(1, 1, 7, 8);
    check(7, 1, 0, 5);
    check(2, 2, 1, 5);
    check(0, 0, 5, 2);
    check(4, 4, 4, 12);
}
