#include "../src/meeting_rooms_iii.hpp"

#include "check.hpp"

static MeetingRoomsIII solution;

TEST(examples) {
    expectEqual(0, solution.mostBooked(2, {{0, 10}, {1, 5}, {2, 7}, {3, 4}}));
    expectEqual(1, solution.mostBooked(3, {{1, 20}, {2, 10}, {3, 5}, {4, 9}, {6, 8}}));
    expectEqual(0, solution.mostBooked(4, {{18, 19}, {3, 12}, {17, 19}, {2, 13}, {7, 10}}));
    expectEqual(0, solution.mostBooked(1, {{5, 6}}));
}
