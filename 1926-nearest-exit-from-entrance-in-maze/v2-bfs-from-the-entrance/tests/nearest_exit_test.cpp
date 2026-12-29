#include "../src/nearest_exit.hpp"

#include <string>
#include <vector>

#include "check.hpp"

static NearestExit solution;

static std::vector<std::string> m(const std::vector<std::string>& rows) { return rows; }

TEST(examples) {
    expectEqual(1, solution.nearestExit(m({"++.+", "...+", "+++."}), {1, 2}));
    expectEqual(2, solution.nearestExit(m({"+++", "...", "+++"}), {1, 0}));
    expectEqual(-1, solution.nearestExit(m({".+"}), {0, 0}));
}
