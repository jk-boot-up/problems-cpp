#include "../src/course_schedule_ii.hpp"

#include <iterator>
#include <vector>

#include "check.hpp"

static CourseScheduleII solution;

static void assertValid(int n, const std::vector<std::vector<int>>& pre, const std::vector<int>& order) {
    expectEqual(n, std::ssize(order));
    std::vector<int> pos(n);
    for (int i = 0; i < n; ++i) pos[order[i]] = i;
    for (const std::vector<int>& p : pre) expectTrue(pos[p[1]] < pos[p[0]]);
}

TEST(diamond) {
    std::vector<std::vector<int>> pre = {{1, 0}, {2, 0}, {3, 1}, {3, 2}};
    assertValid(4, pre, solution.findOrder(4, pre));
}

TEST(cycle) { expectEqual({}, solution.findOrder(2, {{1, 0}, {0, 1}})); }

TEST(single) { expectEqual({0}, solution.findOrder(1, {})); }
