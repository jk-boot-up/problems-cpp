#include "../src/visible_people_in_queue.hpp"

#include "check.hpp"

static VisiblePeopleInQueue solution;

TEST(examples) {
    expectEqual({3, 1, 2, 1, 1, 0}, solution.canSeePersonsCount({10, 6, 8, 5, 11, 9}));
    expectEqual({4, 1, 1, 1, 0}, solution.canSeePersonsCount({5, 1, 2, 3, 10}));
    expectEqual({0}, solution.canSeePersonsCount({4}));
    expectEqual({1, 1, 0}, solution.canSeePersonsCount({3, 2, 1}));
}
