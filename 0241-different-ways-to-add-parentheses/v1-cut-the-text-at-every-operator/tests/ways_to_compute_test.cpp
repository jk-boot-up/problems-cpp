#include "../src/ways_to_compute.hpp"

#include <algorithm>
#include <string>
#include <vector>

#include "check.hpp"

static WaysToCompute solution;

static std::vector<int> sorted(const std::string& expression) {
    std::vector<int> out = solution.diffWaysToCompute(expression);
    std::sort(out.begin(), out.end());
    return out;
}

TEST(examples) {
    expectEqual({0, 2}, sorted("2-1-1"));
    expectEqual({-34, -14, -10, -10, 10}, sorted("2*3-4*5"));
    expectEqual({11}, sorted("11"));
}
