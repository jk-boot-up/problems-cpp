#include "../src/maximal_rectangle.hpp"

#include <string>
#include <vector>

#include "check.hpp"

static MaximalRectangle solution;

static std::vector<std::string> m(const std::vector<std::string>& rows) { return rows; }

TEST(example) { expectEqual(6, solution.maximalRectangle(m({"10100", "10111", "11111", "10010"}))); }

TEST(small) {
    expectEqual(0, solution.maximalRectangle(m({"0"})));
    expectEqual(1, solution.maximalRectangle(m({"1"})));
}
