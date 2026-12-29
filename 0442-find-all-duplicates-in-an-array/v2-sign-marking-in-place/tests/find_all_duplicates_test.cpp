#include "../src/find_all_duplicates.hpp"

#include "check.hpp"

static FindAllDuplicates solution;

TEST(examples) {
    expectEqual({2, 3}, solution.findDuplicates({4, 3, 2, 7, 8, 2, 3, 1}));
    expectEqual({1}, solution.findDuplicates({1, 1, 2}));
    expectEqual({}, solution.findDuplicates({1}));
}
