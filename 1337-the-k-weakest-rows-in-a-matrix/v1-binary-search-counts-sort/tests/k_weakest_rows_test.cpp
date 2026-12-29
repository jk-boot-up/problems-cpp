#include "../src/k_weakest_rows.hpp"

#include "check.hpp"

static KWeakestRows solution;

TEST(examples) {
    expectEqual({2, 0, 3},
                solution.kWeakestRows(
                    {{1, 1, 0, 0, 0}, {1, 1, 1, 1, 0}, {1, 0, 0, 0, 0}, {1, 1, 0, 0, 0}, {1, 1, 1, 1, 1}}, 3));
    expectEqual({0, 2}, solution.kWeakestRows({{1, 0, 0, 0}, {1, 1, 1, 1}, {1, 0, 0, 0}, {1, 0, 0, 0}}, 2));
    expectEqual({1, 0}, solution.kWeakestRows({{1, 1}, {0, 0}}, 2));
}
