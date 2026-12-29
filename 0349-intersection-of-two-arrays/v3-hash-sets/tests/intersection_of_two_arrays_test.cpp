#include "../src/intersection_of_two_arrays.hpp"

#include <set>
#include <vector>

#include "check.hpp"

static IntersectionOfTwoArrays solution;

static std::set<int> set(const std::vector<int>& a) {
    std::set<int> s;
    for (int x : a) s.insert(x);
    return s;
}

TEST(examples) {
    expectEqual({2}, solution.intersection({1, 2, 2, 1}, {2, 2}));
    expectEqual(std::set<int>{4, 9}, set(solution.intersection({4, 9, 5}, {9, 4, 9, 8, 4})));
}
