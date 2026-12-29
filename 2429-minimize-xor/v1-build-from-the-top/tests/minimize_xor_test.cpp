#include "../src/minimize_xor.hpp"

#include "check.hpp"

static MinimizeXor solution;

TEST(examples) {
    expectEqual(3, solution.minimizeXor(3, 5));
    expectEqual(3, solution.minimizeXor(1, 12));
    expectEqual(24, solution.minimizeXor(25, 72));
    expectEqual(1000000000, solution.minimizeXor(1000000000, 1000000000));
    expectEqual(8, solution.minimizeXor(13, 1));
}
