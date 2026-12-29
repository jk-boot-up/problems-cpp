#include "../src/candy.hpp"

#include "check.hpp"

static Candy solution;

TEST(valley) { expectEqual(5, solution.candy({1, 0, 2})); }

TEST(equalNeighbours) { expectEqual(4, solution.candy({1, 2, 2})); }

TEST(decreasing) { expectEqual(6, solution.candy({3, 2, 1})); }

TEST(single) { expectEqual(1, solution.candy({7})); }
