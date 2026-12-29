#include "../src/visit_all_points.hpp"

#include "check.hpp"

static VisitAllPoints solution;

TEST(examples) {
    expectEqual(7, solution.minTimeToVisitAllPoints({{1, 1}, {3, 4}, {-1, 0}}));
    expectEqual(5, solution.minTimeToVisitAllPoints({{3, 2}, {-2, 2}}));
    expectEqual(0, solution.minTimeToVisitAllPoints({{4, 4}}));
}
