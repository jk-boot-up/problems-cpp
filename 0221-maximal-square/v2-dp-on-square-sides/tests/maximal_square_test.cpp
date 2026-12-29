#include "../src/maximal_square.hpp"

#include <string>
#include <vector>

#include "check.hpp"

static MaximalSquare solution;

static std::vector<std::string> m(const std::vector<std::string>& rows) { return rows; }

TEST(example) { expectEqual(4, solution.maximalSquare(m({"10100", "10111", "11111", "10010"}))); }

TEST(small) {
    expectEqual(1, solution.maximalSquare(m({"01", "10"})));
    expectEqual(0, solution.maximalSquare(m({"0"})));
}

TEST(full) { expectEqual(9, solution.maximalSquare(m({"111", "111", "111"}))); }
