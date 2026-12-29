#include "../src/h_index.hpp"

#include "check.hpp"

static HIndex solution;

TEST(example1) { expectEqual(3, solution.hIndex({3, 0, 6, 1, 5})); }

TEST(example2) { expectEqual(1, solution.hIndex({1, 3, 1})); }

TEST(noCitations) { expectEqual(0, solution.hIndex({0, 0})); }

TEST(allHighlyCited) { expectEqual(3, solution.hIndex({100, 100, 100})); }
