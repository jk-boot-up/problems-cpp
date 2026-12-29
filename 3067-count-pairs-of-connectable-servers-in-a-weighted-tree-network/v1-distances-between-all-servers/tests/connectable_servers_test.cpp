#include "../src/connectable_servers.hpp"

#include "check.hpp"

static ConnectableServers solution;

TEST(examples) {
    expectEqual({0, 4, 6, 6, 4, 0},
                solution.countPairsOfConnectableServers({{0, 1, 1}, {1, 2, 5}, {2, 3, 13}, {3, 4, 9}, {4, 5, 2}}, 1));
    expectEqual({2, 0, 0, 0, 0, 0, 2}, solution.countPairsOfConnectableServers(
                                           {{0, 6, 3}, {6, 5, 3}, {0, 3, 1}, {3, 2, 7}, {3, 1, 6}, {3, 4, 2}}, 3));
    expectEqual({0, 0}, solution.countPairsOfConnectableServers({{0, 1, 4}}, 2));
}
