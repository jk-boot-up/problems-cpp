#include "../src/network_delay_time.hpp"

#include "check.hpp"

static NetworkDelayTime solution;

TEST(examples) {
    expectEqual(2, solution.networkDelayTime({{2, 1, 1}, {2, 3, 1}, {3, 4, 1}}, 4, 2));
    expectEqual(1, solution.networkDelayTime({{1, 2, 1}}, 2, 1));
    expectEqual(-1, solution.networkDelayTime({{1, 2, 1}}, 2, 2));
}

TEST(shorterIndirectPath) { expectEqual(3, solution.networkDelayTime({{1, 2, 5}, {1, 3, 1}, {3, 2, 2}}, 3, 1)); }
