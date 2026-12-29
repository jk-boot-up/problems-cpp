#include "../src/make_complementary.hpp"

#include "check.hpp"

static MakeComplementary solution;

TEST(examples) {
    expectEqual(1, solution.minMoves({1, 2, 4, 3}, 4));
    expectEqual(2, solution.minMoves({1, 2, 2, 1}, 2));
    expectEqual(0, solution.minMoves({1, 2, 1, 2}, 2));
}
