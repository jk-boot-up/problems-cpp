#include "../src/ordered_triplet_value.hpp"

#include "check.hpp"

static OrderedTripletValue solution;

TEST(examples) {
    expectEqual(77LL, solution.maximumTripletValue({12, 6, 1, 2, 7}));
    expectEqual(133LL, solution.maximumTripletValue({1, 10, 3, 4, 19}));
    expectEqual(0LL, solution.maximumTripletValue({1, 2, 3}));
    expectEqual(999999000000LL, solution.maximumTripletValue({1000000, 1, 1000000}));
}
