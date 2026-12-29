#include "../src/most_profitable_path.hpp"

#include "check.hpp"

static MostProfitablePath solution;

TEST(examples) {
    expectEqual(6, solution.mostProfitablePath({{0, 1}, {1, 2}, {1, 3}, {3, 4}}, 3, {-2, 4, 2, -4, 6}));
    expectEqual(-7280, solution.mostProfitablePath({{0, 1}}, 1, {-7280, 2350}));
    expectEqual(14, solution.mostProfitablePath({{0, 1}, {1, 2}, {0, 3}}, 2, {4, 20, 6, 2}));
}
