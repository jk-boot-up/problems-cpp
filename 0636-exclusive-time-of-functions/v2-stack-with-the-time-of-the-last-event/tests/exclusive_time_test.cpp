#include "../src/exclusive_time.hpp"

#include "check.hpp"

static ExclusiveTime solution;

TEST(examples) {
    expectEqual({3, 4}, solution.exclusiveTime(2, {"0:start:0", "1:start:2", "1:end:5", "0:end:6"}));
    expectEqual({8},
                solution.exclusiveTime(1, {"0:start:0", "0:start:2", "0:end:5", "0:start:6", "0:end:6", "0:end:7"}));
    expectEqual({7, 1},
                solution.exclusiveTime(2, {"0:start:0", "0:start:2", "0:end:5", "1:start:6", "1:end:6", "0:end:7"}));
}
