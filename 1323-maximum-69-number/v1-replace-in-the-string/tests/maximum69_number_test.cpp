#include "../src/maximum69_number.hpp"

#include "check.hpp"

static Maximum69Number solution;

TEST(examples) {
    expectEqual(9969, solution.maximum69Number(9669));
    expectEqual(9999, solution.maximum69Number(9996));
    expectEqual(9999, solution.maximum69Number(9999));
    expectEqual(9, solution.maximum69Number(6));
}
