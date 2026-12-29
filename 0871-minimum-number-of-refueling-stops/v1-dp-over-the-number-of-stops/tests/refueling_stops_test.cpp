#include "../src/refueling_stops.hpp"

#include "check.hpp"

static RefuelingStops solution;

TEST(examples) {
    expectEqual(0, solution.minRefuelStops(1, 1, {}));
    expectEqual(-1, solution.minRefuelStops(100, 1, {{10, 100}}));
    expectEqual(2, solution.minRefuelStops(100, 10, {{10, 60}, {20, 30}, {30, 30}, {60, 40}}));
    expectEqual(-1, solution.minRefuelStops(1000, 83,
                                            {{25, 27},
                                             {36, 187},
                                             {140, 186},
                                             {378, 6},
                                             {492, 202},
                                             {517, 89},
                                             {579, 234},
                                             {673, 86},
                                             {808, 53},
                                             {954, 49}}));
}
