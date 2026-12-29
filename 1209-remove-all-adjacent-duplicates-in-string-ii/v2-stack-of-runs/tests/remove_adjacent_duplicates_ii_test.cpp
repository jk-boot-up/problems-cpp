#include "../src/remove_adjacent_duplicates_ii.hpp"

#include <string>

#include "check.hpp"

static RemoveAdjacentDuplicatesII solution;

static void removes(const std::string& s, int k, const std::string& expected) {
    expectEqual(expected, solution.removeDuplicates(s, k));
}

TEST(removesTable) {
    removes("abcd", 2, "abcd");
    removes("deeedbbcccbdaa", 3, "aa");
    removes("pbbcggttciiippooaais", 2, "ps");
    removes("aaaa", 2, "");
    removes("aaaaa", 3, "aa");
}
