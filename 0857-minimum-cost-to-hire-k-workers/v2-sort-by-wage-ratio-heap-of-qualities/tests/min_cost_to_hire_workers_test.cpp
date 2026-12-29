#include "../src/min_cost_to_hire_workers.hpp"

#include "check.hpp"

static MinCostToHireWorkers solution;

TEST(examples) {
    expectNear(105.0, solution.mincostToHireWorkers({10, 20, 5}, {70, 50, 30}, 2), 1e-5);
    expectNear(30.66667, solution.mincostToHireWorkers({3, 1, 10, 10, 1}, {4, 8, 2, 2, 7}, 3), 1e-5);
    expectNear(7.0, solution.mincostToHireWorkers({4}, {7}, 1), 1e-5);
}
