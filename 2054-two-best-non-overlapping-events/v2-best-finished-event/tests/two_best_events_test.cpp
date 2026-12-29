#include "../src/two_best_events.hpp"

#include "check.hpp"

static TwoBestEvents solution;

TEST(examples) {
    expectEqual(4, solution.maxTwoEvents({{1, 3, 2}, {4, 5, 2}, {2, 4, 3}}));
    expectEqual(5, solution.maxTwoEvents({{1, 3, 2}, {4, 5, 2}, {1, 5, 5}}));
    expectEqual(8, solution.maxTwoEvents({{1, 5, 3}, {1, 5, 1}, {6, 6, 5}}));
}
