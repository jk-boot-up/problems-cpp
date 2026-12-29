#include "../src/remove_boxes.hpp"

#include "check.hpp"

static RemoveBoxes solution;

TEST(examples) {
    expectEqual(23, solution.removeBoxes({1, 3, 2, 2, 2, 3, 4, 3, 1}));
    expectEqual(9, solution.removeBoxes({1, 1, 1}));
    expectEqual(1, solution.removeBoxes({1}));
    expectEqual(5, solution.removeBoxes({1, 2, 1}));
    expectEqual(11, solution.removeBoxes({1, 2, 1, 3, 1}));
}
