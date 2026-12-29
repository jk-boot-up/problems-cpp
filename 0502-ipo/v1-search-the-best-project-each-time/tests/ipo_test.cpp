#include "../src/ipo.hpp"

#include "check.hpp"

static IPO solution;

TEST(example1) { expectEqual(4, solution.findMaximizedCapital(2, 0, {1, 2, 3}, {0, 1, 1})); }

TEST(example2) { expectEqual(6, solution.findMaximizedCapital(3, 0, {1, 2, 3}, {0, 1, 2})); }

TEST(cannotStart) { expectEqual(0, solution.findMaximizedCapital(1, 0, {1, 2, 3}, {1, 1, 2})); }
