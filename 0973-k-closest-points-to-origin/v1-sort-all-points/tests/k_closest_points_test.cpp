#include "../src/k_closest_points.hpp"

#include <set>
#include <vector>

#include "check.hpp"

static KClosestPoints solution;

static std::set<std::vector<int>> set(const std::vector<std::vector<int>>& pts) {
    std::set<std::vector<int>> s;
    for (const std::vector<int>& p : pts) s.insert({p[0], p[1]});
    return s;
}

TEST(examples) {
    expectEqual(std::set<std::vector<int>>{{-2, 2}}, set(solution.kClosest({{1, 3}, {-2, 2}}, 1)));
    expectEqual(std::set<std::vector<int>>{{3, 3}, {-2, 4}}, set(solution.kClosest({{3, 3}, {5, -1}, {-2, 4}}, 2)));
}
