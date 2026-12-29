#include "../src/subsets_ii.hpp"

#include "check.hpp"

static SubsetsII solution;

TEST(duplicates) { expectEqual({{}, {1}, {1, 2}, {1, 2, 2}, {2}, {2, 2}}, solution.subsetsWithDup({1, 2, 2})); }

TEST(single) { expectEqual({{}, {0}}, solution.subsetsWithDup({0})); }
