#include "../src/eventual_safe_states.hpp"

#include "check.hpp"

static EventualSafeStates solution;

TEST(examples) {
    expectEqual({2, 4, 5, 6}, solution.eventualSafeNodes({{1, 2}, {2, 3}, {5}, {0}, {5}, {}, {}}));
    expectEqual({4}, solution.eventualSafeNodes({{1, 2, 3, 4}, {1, 2}, {3, 4}, {0, 4}, {}}));
    expectEqual({}, solution.eventualSafeNodes({{0}}));
}
