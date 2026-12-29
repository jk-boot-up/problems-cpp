#include "../src/calculate_tax.hpp"

#include "check.hpp"

static CalculateTax solution;

TEST(examples) {
    expectNear(2.65, solution.calculateTax({{3, 50}, {7, 10}, {12, 25}}, 10), 1e-5);
    expectNear(0.25, solution.calculateTax({{1, 0}, {4, 25}, {5, 50}}, 2), 1e-5);
    expectNear(0.0, solution.calculateTax({{2, 50}}, 0), 1e-5);
}
