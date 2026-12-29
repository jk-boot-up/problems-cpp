#include "../src/find_the_town_judge.hpp"

#include "check.hpp"

static FindTheTownJudge solution;

TEST(examples) {
    expectEqual(2, solution.findJudge(2, {{1, 2}}));
    expectEqual(3, solution.findJudge(3, {{1, 3}, {2, 3}}));
    expectEqual(-1, solution.findJudge(3, {{1, 3}, {2, 3}, {3, 1}}));
    expectEqual(1, solution.findJudge(1, {}));
}
