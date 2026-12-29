#include "../src/minimum_delete_sum.hpp"

#include <string>

#include "check.hpp"

static MinimumDeleteSum solution;

static void cost(const std::string& a, const std::string& b, int expected) {
    expectEqual(expected, solution.minimumDeleteSum(a, b));
}

TEST(costTable) {
    cost("sea", "eat", 231);
    cost("delete", "leet", 403);
    cost("a", "a", 0);
    cost("a", "b", 195);
}
