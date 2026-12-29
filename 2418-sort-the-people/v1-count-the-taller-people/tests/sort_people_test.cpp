#include "../src/sort_people.hpp"

#include "check.hpp"

static SortPeople solution;

TEST(examples) {
    expectEqual({"Mary", "Emma", "John"}, solution.sortPeople({"Mary", "John", "Emma"}, {180, 165, 170}));
    expectEqual({"Bob", "Alice", "Bob"}, solution.sortPeople({"Alice", "Bob", "Bob"}, {155, 185, 150}));
}
