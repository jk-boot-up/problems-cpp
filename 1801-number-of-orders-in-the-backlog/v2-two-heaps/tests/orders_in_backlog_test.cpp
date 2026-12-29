#include "../src/orders_in_backlog.hpp"

#include "check.hpp"

static OrdersInBacklog solution;

TEST(examples) {
    expectEqual(6, solution.getNumberOfBacklogOrders({{10, 5, 0}, {15, 2, 1}, {25, 1, 1}, {30, 4, 0}}));
    expectEqual(999999984,
                solution.getNumberOfBacklogOrders({{7, 1000000000, 1}, {15, 3, 0}, {5, 999999995, 0}, {5, 1, 1}}));
    expectEqual(0, solution.getNumberOfBacklogOrders({{5, 3, 0}, {5, 3, 1}}));
}
