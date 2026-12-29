#include "../src/max_events_attended.hpp"

#include "check.hpp"

static MaxEventsAttended solution;

TEST(examples) {
    expectEqual(3, solution.maxEvents({{1, 2}, {2, 3}, {3, 4}}));
    expectEqual(4, solution.maxEvents({{1, 2}, {2, 3}, {3, 4}, {1, 2}}));
    expectEqual(4, solution.maxEvents({{1, 4}, {4, 4}, {2, 2}, {3, 4}, {1, 1}}));
    expectEqual(1, solution.maxEvents({{5, 5}, {5, 5}}));
}
