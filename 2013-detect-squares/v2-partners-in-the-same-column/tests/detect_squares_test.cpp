#include "../src/detect_squares.hpp"

#include "check.hpp"

TEST(examples) {
    DetectSquares d;
    d.add({3, 10});
    d.add({11, 2});
    d.add({3, 2});
    expectEqual(1, d.count({11, 10}));
    expectEqual(0, d.count({14, 8}));
    d.add({11, 2});
    expectEqual(2, d.count({11, 10}));
    d.add({19, 2});
    d.add({19, 10});
    expectEqual(4, d.count({11, 10}));
    expectEqual(0, DetectSquares().count({0, 0}));
}
