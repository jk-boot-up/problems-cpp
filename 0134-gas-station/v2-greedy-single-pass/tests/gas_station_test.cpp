#include "../src/gas_station.hpp"

#include "check.hpp"

static GasStation solution;

TEST(example1) { expectEqual(3, solution.canCompleteCircuit({1, 2, 3, 4, 5}, {3, 4, 5, 1, 2})); }

TEST(impossible) { expectEqual(-1, solution.canCompleteCircuit({2, 3, 4}, {3, 4, 3})); }

TEST(singleStation) { expectEqual(0, solution.canCompleteCircuit({5}, {4})); }
