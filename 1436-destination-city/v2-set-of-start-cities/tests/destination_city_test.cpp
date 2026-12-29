#include "../src/destination_city.hpp"

#include "check.hpp"

static DestinationCity solution;

TEST(examples) {
    expectEqual("Sao Paulo", solution.destCity({{"London", "New York"}, {"New York", "Lima"}, {"Lima", "Sao Paulo"}}));
    expectEqual("A", solution.destCity({{"B", "C"}, {"D", "B"}, {"C", "A"}}));
    expectEqual("Z", solution.destCity({{"A", "Z"}}));
}
