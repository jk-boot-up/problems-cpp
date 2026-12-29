#include "../src/permutations_ii.hpp"

#include <iterator>

#include "check.hpp"

static PermutationsII solution;

TEST(duplicates) { expectEqual({{1, 1, 2}, {1, 2, 1}, {2, 1, 1}}, solution.permuteUnique({1, 1, 2})); }

TEST(distinct) { expectEqual(6, std::ssize(solution.permuteUnique({1, 2, 3}))); }
