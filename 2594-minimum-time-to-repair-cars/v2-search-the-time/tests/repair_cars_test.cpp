#include "../src/repair_cars.hpp"

#include "check.hpp"

static RepairCars solution;

TEST(examples) {
    expectEqual(16LL, solution.repairCars({4, 2, 3, 1}, 10));
    expectEqual(16LL, solution.repairCars({5, 1, 8}, 6));
    expectEqual(100000000000000LL, solution.repairCars({100}, 1000000));
}
