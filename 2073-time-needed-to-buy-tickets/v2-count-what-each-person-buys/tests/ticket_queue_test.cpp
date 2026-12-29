#include "../src/ticket_queue.hpp"

#include "check.hpp"

static TicketQueue solution;

TEST(examples) {
    expectEqual(6, solution.timeRequiredToBuy({2, 3, 2}, 2));
    expectEqual(8, solution.timeRequiredToBuy({5, 1, 1, 1}, 0));
    expectEqual(1, solution.timeRequiredToBuy({1, 9}, 0));
}
