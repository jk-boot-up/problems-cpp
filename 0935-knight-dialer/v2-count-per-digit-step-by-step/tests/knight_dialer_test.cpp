#include "../src/knight_dialer.hpp"

#include "check.hpp"

static KnightDialer solution;

TEST(examples) {
    expectEqual(10, solution.knightDialer(1));
    expectEqual(20, solution.knightDialer(2));
    expectEqual(46, solution.knightDialer(3));
    expectEqual(104, solution.knightDialer(4));
    expectEqual(136006598, solution.knightDialer(3131));
}
