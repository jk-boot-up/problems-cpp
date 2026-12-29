#include "../src/median_finder.hpp"

#include <iterator>
#include <vector>

#include "check.hpp"

TEST(example) {
    MedianFinder m;
    m.addNum(1);
    m.addNum(2);
    expectEqual(1.5, m.findMedian());
    m.addNum(3);
    expectEqual(2.0, m.findMedian());
}

TEST(unsortedStream) {
    MedianFinder m;
    std::vector<int> stream = {5, 15, 1, 3, 8, 7, 9, 10};
    std::vector<double> expected = {5, 10, 5, 4, 5, 6, 7, 7.5};
    for (int i = 0; i < std::ssize(stream); ++i) {
        m.addNum(stream[i]);
        expectEqual(expected[i], m.findMedian());
    }
}
