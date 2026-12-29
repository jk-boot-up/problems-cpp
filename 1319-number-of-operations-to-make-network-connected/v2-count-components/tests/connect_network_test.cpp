#include "../src/connect_network.hpp"

#include "check.hpp"

static ConnectNetwork solution;

TEST(examples) {
    expectEqual(1, solution.makeConnected(4, {{0, 1}, {0, 2}, {1, 2}}));
    expectEqual(2, solution.makeConnected(6, {{0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}}));
    expectEqual(-1, solution.makeConnected(6, {{0, 1}, {0, 2}, {0, 3}, {1, 2}}));
    expectEqual(0, solution.makeConnected(1, {}));
}
