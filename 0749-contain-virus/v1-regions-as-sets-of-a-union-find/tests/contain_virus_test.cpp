#include "../src/contain_virus.hpp"

#include "check.hpp"

static ContainVirus solution;

TEST(examples) {
    expectEqual(
        10,
        solution.containVirus(
            {{0, 1, 0, 0, 0, 0, 0, 1}, {0, 1, 0, 0, 0, 0, 0, 1}, {0, 0, 0, 0, 0, 0, 0, 1}, {0, 0, 0, 0, 0, 0, 0, 0}}));
    expectEqual(4, solution.containVirus({{1, 1, 1}, {1, 0, 1}, {1, 1, 1}}));
    expectEqual(13, solution.containVirus(
                        {{1, 1, 1, 0, 0, 0, 0, 0, 0}, {1, 0, 1, 0, 1, 1, 1, 1, 1}, {1, 1, 1, 0, 0, 0, 0, 0, 0}}));
    expectEqual(0, solution.containVirus({{1}}));
}
