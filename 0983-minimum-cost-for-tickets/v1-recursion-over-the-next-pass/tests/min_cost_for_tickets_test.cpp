#include "../src/min_cost_for_tickets.hpp"

#include "check.hpp"

static MinCostForTickets solution;

TEST(examples) {
    expectEqual(11, solution.mincostTickets({1, 4, 6, 7, 8, 20}, {2, 7, 15}));
    expectEqual(17, solution.mincostTickets({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 30, 31}, {2, 7, 15}));
    expectEqual(2, solution.mincostTickets({5}, {2, 7, 15}));
    expectEqual(2, solution.mincostTickets({1, 2, 3, 300}, {9, 2, 1}));
}
