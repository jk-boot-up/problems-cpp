#include "../src/plus_one.hpp"

#include "check.hpp"

static PlusOne solution;

TEST(simple) { expectEqual({1, 2, 4}, solution.plusOne({1, 2, 3})); }

TEST(carry) { expectEqual({1, 3, 0, 0}, solution.plusOne({1, 2, 9, 9})); }

TEST(allNines) { expectEqual({1, 0, 0}, solution.plusOne({9, 9})); }
