#include "../src/zero_request_servers.hpp"

#include "check.hpp"

static ZeroRequestServers solution;

TEST(examples) {
    expectEqual({1, 2}, solution.countServers(3, {{1, 3}, {2, 6}, {1, 5}}, 5, {10, 11}));
    expectEqual({0, 1}, solution.countServers(3, {{2, 4}, {2, 1}, {1, 2}, {3, 1}}, 2, {3, 4}));
    expectEqual({1, 2, 0}, solution.countServers(2, {{1, 3}, {2, 9}, {1, 8}}, 2, {4, 6, 10}));
}
