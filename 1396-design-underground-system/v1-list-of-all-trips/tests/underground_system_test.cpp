#include "../src/underground_system.hpp"

#include "check.hpp"

TEST(example) {
    UndergroundSystem u;
    u.checkIn(45, "Leyton", 3);
    u.checkIn(32, "Paradise", 8);
    u.checkIn(27, "Leyton", 10);
    u.checkOut(45, "Waterloo", 15);
    u.checkOut(27, "Waterloo", 20);
    u.checkOut(32, "Cambridge", 22);
    expectNear(14.0, u.getAverageTime("Paradise", "Cambridge"), 1e-9);
    expectNear(11.0, u.getAverageTime("Leyton", "Waterloo"), 1e-9);
    u.checkIn(10, "Leyton", 24);
    expectNear(11.0, u.getAverageTime("Leyton", "Waterloo"), 1e-9);
    u.checkOut(10, "Waterloo", 38);
    expectNear(12.0, u.getAverageTime("Leyton", "Waterloo"), 1e-9);
}

TEST(directionMatters) {
    UndergroundSystem u;
    u.checkIn(1, "A", 0);
    u.checkOut(1, "B", 5);
    u.checkIn(1, "B", 10);
    u.checkOut(1, "A", 30);
    expectNear(5.0, u.getAverageTime("A", "B"), 1e-9);
    expectNear(20.0, u.getAverageTime("B", "A"), 1e-9);
}
