#include "../src/sliding_puzzle.hpp"

#include "check.hpp"

static SlidingPuzzle solution;

TEST(examples) {
    expectEqual(1, solution.slidingPuzzle({{1, 2, 3}, {4, 0, 5}}));
    expectEqual(-1, solution.slidingPuzzle({{1, 2, 3}, {5, 4, 0}}));
    expectEqual(5, solution.slidingPuzzle({{4, 1, 2}, {5, 0, 3}}));
    expectEqual(0, solution.slidingPuzzle({{1, 2, 3}, {4, 5, 0}}));
    expectEqual(14, solution.slidingPuzzle({{3, 2, 4}, {1, 5, 0}}));
}
