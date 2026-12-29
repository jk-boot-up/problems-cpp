#include "../src/parking_system.hpp"

#include "check.hpp"

TEST(examples) {
    ParkingSystem p(1, 1, 0);
    expectTrue(p.addCar(1));
    expectTrue(p.addCar(2));
    expectFalse(p.addCar(3));
    expectFalse(p.addCar(1));
}
