#include "../src/maximum_invitations.hpp"

#include "check.hpp"

static MaximumInvitations solution;

TEST(examples) {
    expectEqual(3, solution.maximumInvitations({2, 2, 1, 2}));
    expectEqual(3, solution.maximumInvitations({1, 2, 0}));
    expectEqual(4, solution.maximumInvitations({3, 0, 1, 4, 1}));
    expectEqual(6, solution.maximumInvitations({1, 0, 0, 2, 1, 4, 7, 8, 9, 6, 7, 10, 8}));
    expectEqual(4, solution.maximumInvitations({1, 0, 3, 2}));
}
