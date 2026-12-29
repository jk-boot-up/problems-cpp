#include "../src/beautiful_arrangement.hpp"

#include "check.hpp"

static BeautifulArrangement solution;

TEST(examples) {
    expectEqual(2, solution.countArrangement(2));
    expectEqual(1, solution.countArrangement(1));
    expectEqual(3, solution.countArrangement(3));
    expectEqual(8, solution.countArrangement(4));
    expectEqual(24679, solution.countArrangement(15));
}
