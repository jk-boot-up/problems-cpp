#include "../src/shortest_beautiful_substring.hpp"

#include "check.hpp"

static ShortestBeautifulSubstring solution;

TEST(examples) {
    expectEqual("11001", solution.shortestBeautifulSubstring("100011001", 3));
    expectEqual("11", solution.shortestBeautifulSubstring("1011", 2));
    expectEqual("", solution.shortestBeautifulSubstring("000", 1));
    expectEqual("1", solution.shortestBeautifulSubstring("0010", 1));
}
