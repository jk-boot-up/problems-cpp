#include "../src/sort_colors.hpp"

#include <vector>

#include "check.hpp"

static SortColors solution;

TEST(examples) {
    std::vector<int> a = {2, 0, 2, 1, 1, 0};
    solution.sortColors(a);
    expectEqual({0, 0, 1, 1, 2, 2}, a);
    std::vector<int> b = {2, 0, 1};
    solution.sortColors(b);
    expectEqual({0, 1, 2}, b);
}
