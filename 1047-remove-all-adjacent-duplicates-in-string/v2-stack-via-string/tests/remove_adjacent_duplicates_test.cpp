#include "../src/remove_adjacent_duplicates.hpp"

#include <string>

#include "check.hpp"

static RemoveAdjacentDuplicates solution;

static void removes(const std::string& s, const std::string& expected) {
    expectEqual(expected, solution.removeDuplicates(s));
}

TEST(removesTable) {
    removes("abbaca", "ca");
    removes("azxxzy", "ay");
    removes("aa", "");
    removes("abc", "abc");
}
