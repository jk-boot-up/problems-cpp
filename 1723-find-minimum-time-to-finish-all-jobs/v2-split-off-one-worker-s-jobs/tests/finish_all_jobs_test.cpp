#include "../src/finish_all_jobs.hpp"

#include "check.hpp"

static FinishAllJobs solution;

TEST(examples) {
    expectEqual(3, solution.minimumTimeRequired({3, 2, 3}, 3));
    expectEqual(11, solution.minimumTimeRequired({1, 2, 4, 7, 8}, 2));
    expectEqual(10, solution.minimumTimeRequired({10}, 1));
    expectEqual(12, solution.minimumTimeRequired({5, 5, 4, 4, 4}, 2));
}
