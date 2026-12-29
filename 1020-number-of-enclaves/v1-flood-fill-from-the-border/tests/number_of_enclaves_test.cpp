#include "../src/number_of_enclaves.hpp"

#include "check.hpp"

static NumberOfEnclaves solution;

TEST(examples) {
    expectEqual(3, solution.numEnclaves({{0, 0, 0, 0}, {1, 0, 1, 0}, {0, 1, 1, 0}, {0, 0, 0, 0}}));
    expectEqual(0, solution.numEnclaves({{0, 1, 1, 0}, {0, 0, 1, 0}, {0, 0, 1, 0}, {0, 0, 0, 0}}));
    expectEqual(0, solution.numEnclaves({{1}}));
    expectEqual(1, solution.numEnclaves({{0, 0, 0}, {0, 1, 0}, {0, 0, 0}}));
}
