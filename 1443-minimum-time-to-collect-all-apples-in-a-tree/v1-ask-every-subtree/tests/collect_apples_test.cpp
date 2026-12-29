#include "../src/collect_apples.hpp"

#include "check.hpp"

static CollectApples solution;

TEST(examples) {
    expectEqual(8, solution.minTime(7, {{0, 1}, {0, 2}, {1, 4}, {1, 5}, {2, 3}, {2, 6}},
                                    {false, false, true, false, true, true, false}));
    expectEqual(6, solution.minTime(7, {{0, 1}, {0, 2}, {1, 4}, {1, 5}, {2, 3}, {2, 6}},
                                    {false, false, true, false, false, true, false}));
    expectEqual(0, solution.minTime(7, {{0, 1}, {0, 2}, {1, 4}, {1, 5}, {2, 3}, {2, 6}},
                                    {false, false, false, false, false, false, false}));
    expectEqual(4, solution.minTime(4, {{0, 2}, {0, 3}, {1, 2}}, {false, true, false, false}));
}
