#include "../src/allocate_mailboxes.hpp"

#include "check.hpp"

static AllocateMailboxes solution;

TEST(examples) {
    expectEqual(5, solution.minDistance({1, 4, 8, 10, 20}, 3));
    expectEqual(9, solution.minDistance({2, 3, 5, 12, 18}, 2));
    expectEqual(8, solution.minDistance({7, 4, 6, 1}, 1));
    expectEqual(0, solution.minDistance({3, 6, 14, 10}, 4));
}
