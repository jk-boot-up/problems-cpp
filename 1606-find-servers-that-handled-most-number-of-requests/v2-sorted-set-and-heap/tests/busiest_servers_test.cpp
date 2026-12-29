#include "../src/busiest_servers.hpp"

#include "check.hpp"

static BusiestServers solution;

TEST(examples) {
    expectEqual({1}, solution.busiestServers(3, {1, 2, 3, 4, 5}, {5, 2, 3, 3, 3}));
    expectEqual({0}, solution.busiestServers(3, {1, 2, 3, 4}, {1, 2, 1, 2}));
    expectEqual({0, 1, 2}, solution.busiestServers(3, {1, 2, 3}, {10, 12, 11}));
    expectEqual({1}, solution.busiestServers(3, {1, 2, 3, 4, 8, 9, 10}, {5, 2, 10, 3, 1, 2, 2}));
}
