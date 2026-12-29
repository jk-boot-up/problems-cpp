#include "../src/search_insert_position.hpp"

#include "check.hpp"

static SearchInsertPosition solution;

static void finds(int target, int expected) { expectEqual(expected, solution.searchInsert({1, 3, 5, 6}, target)); }

TEST(findsTable) {
    finds(5, 2);
    finds(2, 1);
    finds(7, 4);
    finds(0, 0);
    finds(1, 0);
    finds(6, 3);
}
