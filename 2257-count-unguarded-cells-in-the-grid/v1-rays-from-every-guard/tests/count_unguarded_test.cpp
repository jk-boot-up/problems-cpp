#include "../src/count_unguarded.hpp"

#include "check.hpp"

static CountUnguarded solution;

TEST(examples) {
    expectEqual(7, solution.countUnguarded(4, 6, {{0, 0}, {1, 1}, {2, 3}}, {{0, 1}, {2, 2}, {1, 4}}));
    expectEqual(4, solution.countUnguarded(3, 3, {{1, 1}}, {{0, 1}, {1, 0}, {2, 1}, {1, 2}}));
    expectEqual(0, solution.countUnguarded(1, 3, {{0, 1}}, {}));
}
