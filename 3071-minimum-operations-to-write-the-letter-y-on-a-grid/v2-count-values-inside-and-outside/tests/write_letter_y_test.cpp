#include "../src/write_letter_y.hpp"

#include "check.hpp"

static WriteLetterY solution;

TEST(examples) {
    expectEqual(3, solution.minimumOperationsToWriteY({{1, 2, 2}, {1, 1, 0}, {0, 1, 0}}));
    expectEqual(12, solution.minimumOperationsToWriteY(
                        {{0, 1, 0, 1, 0}, {2, 1, 0, 1, 2}, {2, 2, 2, 0, 1}, {2, 2, 2, 2, 2}, {2, 1, 2, 2, 2}}));
    expectEqual(4, solution.minimumOperationsToWriteY({{1, 1, 1}, {1, 1, 1}, {1, 1, 1}}));
}
