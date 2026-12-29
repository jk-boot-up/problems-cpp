#include "../src/common_elements.hpp"

#include "check.hpp"

static CommonElements solution;

TEST(examples) {
    expectEqual({2, 1}, solution.findIntersectionValues({2, 3, 2}, {1, 2}));
    expectEqual({3, 4}, solution.findIntersectionValues({4, 3, 2, 3, 1}, {2, 2, 5, 2, 3, 6}));
    expectEqual({0, 0}, solution.findIntersectionValues({3, 4, 2, 3}, {1, 5}));
}
