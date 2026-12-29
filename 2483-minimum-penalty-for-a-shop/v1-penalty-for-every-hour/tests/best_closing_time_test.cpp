#include "../src/best_closing_time.hpp"

#include "check.hpp"

static BestClosingTime solution;

TEST(examples) {
    expectEqual(2, solution.bestClosingTime("YYNY"));
    expectEqual(0, solution.bestClosingTime("NNNNN"));
    expectEqual(4, solution.bestClosingTime("YYYY"));
    expectEqual(5, solution.bestClosingTime("NYNYYN"));
}
