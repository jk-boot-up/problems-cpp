#include "../src/combinations.hpp"

#include <iterator>

#include "check.hpp"

static Combinations solution;

TEST(fourChooseTwo) { expectEqual({{1, 2}, {1, 3}, {1, 4}, {2, 3}, {2, 4}, {3, 4}}, solution.combine(4, 2)); }

TEST(chooseAll) { expectEqual({{1, 2, 3}}, solution.combine(3, 3)); }

TEST(count) { expectEqual(184756, std::ssize(solution.combine(20, 10))); }
