#include "../src/equal_elements_by_steps.hpp"

#include "check.hpp"

static EqualElementsBySteps solution;

TEST(examples) {
    expectEqual(2, solution.minMoves2({1, 2, 3}));
    expectEqual(16, solution.minMoves2({1, 10, 2, 9}));
    expectEqual(0, solution.minMoves2({5}));
    expectEqual(14, solution.minMoves2({1, 0, 0, 8, 6}));
}
