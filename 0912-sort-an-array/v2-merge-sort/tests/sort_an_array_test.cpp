#include "../src/sort_an_array.hpp"

#include <algorithm>
#include <vector>

#include "check.hpp"

static SortAnArray solution;

TEST(examples) {
    expectEqual({1, 2, 3, 5}, solution.sortArray(lvalue(std::vector<int>{5, 2, 3, 1})));
    expectEqual({0, 0, 1, 1, 2, 5}, solution.sortArray(lvalue(std::vector<int>{5, 1, 1, 2, 0, 0})));
}

TEST(random) {
    Random rnd(5);
    std::vector<int> values(5000);
    for (int& v : values) v = rnd.nextInt(-50'000, 50'000);
    std::vector<int> expected = values;
    std::sort(expected.begin(), expected.end());
    expectEqual(expected, solution.sortArray(values));
}
