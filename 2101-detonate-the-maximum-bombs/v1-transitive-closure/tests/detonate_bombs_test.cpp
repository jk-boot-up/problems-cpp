#include "../src/detonate_bombs.hpp"

#include "check.hpp"

static DetonateBombs solution;

TEST(examples) {
    expectEqual(2, solution.maximumDetonation({{2, 1, 3}, {6, 1, 4}}));
    expectEqual(1, solution.maximumDetonation({{1, 1, 5}, {10, 10, 5}}));
    expectEqual(5, solution.maximumDetonation({{1, 2, 3}, {2, 3, 1}, {3, 4, 2}, {4, 5, 3}, {5, 6, 4}}));
    expectEqual(1, solution.maximumDetonation({{1, 1, 100000}, {100000, 100000, 1}}));
}
