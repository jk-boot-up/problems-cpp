#include "../src/merge_strings_alternately.hpp"

#include <string>

#include "check.hpp"

static MergeStringsAlternately solution;

static void merges(const std::string& a, const std::string& b, const std::string& expected) {
    expectEqual(expected, solution.mergeAlternately(a, b));
}

TEST(mergesTable) {
    merges("abc", "pqr", "apbqcr");
    merges("ab", "pqrs", "apbqrs");
    merges("abcd", "pq", "apbqcd");
}
