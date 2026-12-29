#include "../src/job_schedule_difficulty.hpp"

#include "check.hpp"

static JobScheduleDifficulty solution;

TEST(examples) {
    expectEqual(7, solution.minDifficulty({6, 5, 4, 3, 2, 1}, 2));
    expectEqual(-1, solution.minDifficulty({9, 9, 9}, 4));
    expectEqual(3, solution.minDifficulty({1, 1, 1}, 3));
    expectEqual(843, solution.minDifficulty({11, 111, 22, 222, 33, 333, 44, 444}, 6));
    expectEqual(15, solution.minDifficulty({7, 1, 7, 1, 7, 1}, 3));
    expectEqual(5, solution.minDifficulty({5}, 1));
}
