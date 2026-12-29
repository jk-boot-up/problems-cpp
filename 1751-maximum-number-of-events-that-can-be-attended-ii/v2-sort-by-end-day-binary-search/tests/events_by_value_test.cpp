#include "../src/events_by_value.hpp"

#include "check.hpp"

static EventsByValue solution;

TEST(examples) {
    expectEqual(7, solution.maxValue({{1, 2, 4}, {3, 4, 3}, {2, 3, 1}}, 2));
    expectEqual(10, solution.maxValue({{1, 2, 4}, {3, 4, 3}, {2, 3, 10}}, 2));
    expectEqual(9, solution.maxValue({{1, 1, 1}, {2, 2, 2}, {3, 3, 3}, {4, 4, 4}}, 3));
    expectEqual(5, solution.maxValue({{1, 3, 5}, {3, 5, 4}}, 2));
}
