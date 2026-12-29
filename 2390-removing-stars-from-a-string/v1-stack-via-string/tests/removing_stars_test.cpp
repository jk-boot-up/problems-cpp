#include "../src/removing_stars.hpp"

#include <string>

#include "check.hpp"

static RemovingStars solution;

static void removes(const std::string& s, const std::string& expected) {
    expectEqual(expected, solution.removeStars(s));
}

TEST(removesTable) {
    removes("leet**cod*e", "lecoe");
    removes("erase*****", "");
    removes("abc", "abc");
}
