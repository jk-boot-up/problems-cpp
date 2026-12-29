#include "../src/loud_and_rich.hpp"

#include "check.hpp"

static LoudAndRich solution;

TEST(examples) {
    expectEqual({5, 5, 2, 5, 4, 5, 6, 7}, solution.loudAndRich({{1, 0}, {2, 1}, {3, 1}, {3, 7}, {4, 3}, {5, 3}, {6, 3}},
                                                               {3, 2, 5, 4, 6, 1, 7, 0}));
    expectEqual({0}, solution.loudAndRich({}, {0}));
    expectEqual({0, 0, 0}, solution.loudAndRich({{0, 1}, {1, 2}}, {0, 1, 2}));
}
