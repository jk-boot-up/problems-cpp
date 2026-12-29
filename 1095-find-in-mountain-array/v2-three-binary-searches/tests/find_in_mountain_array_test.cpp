#include "../src/find_in_mountain_array.hpp"

#include <vector>

#include "check.hpp"

static FindInMountainArray solution;

static int find(int target, const std::vector<int>& values) {
    return solution.findInMountainArray(target, MountainArray(values));
}

TEST(examples) {
    expectEqual(2, find(3, {1, 2, 3, 4, 5, 3, 1}));
    expectEqual(-1, find(3, {0, 1, 2, 4, 2, 1}));
    expectEqual(3, find(9, {1, 3, 5, 9, 2}));
    expectEqual(4, find(2, {1, 3, 5, 9, 2}));
    expectEqual(0, find(1, {1, 5, 1}));
}
