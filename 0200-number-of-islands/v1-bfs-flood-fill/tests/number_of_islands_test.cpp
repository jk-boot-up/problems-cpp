#include "../src/number_of_islands.hpp"

#include <string>
#include <vector>

#include "check.hpp"

static NumberOfIslands solution;

static std::vector<std::string> grid(const std::vector<std::string>& rows) { return rows; }

TEST(oneIsland) { expectEqual(1, solution.numIslands(grid({"11110", "11010", "11000", "00000"}))); }

TEST(threeIslands) { expectEqual(3, solution.numIslands(grid({"11000", "11000", "00100", "00011"}))); }

TEST(noLand) { expectEqual(0, solution.numIslands(grid({"000"}))); }
