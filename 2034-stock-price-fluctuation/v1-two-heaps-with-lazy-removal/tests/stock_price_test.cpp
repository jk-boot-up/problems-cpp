#include "../src/stock_price.hpp"

#include "check.hpp"

TEST(examples) {
    StockPrice s;
    s.update(1, 10);
    s.update(2, 5);
    expectEqual(5, s.current());
    expectEqual(10, s.maximum());
    s.update(1, 3);
    expectEqual(5, s.maximum());
    s.update(4, 2);
    expectEqual(2, s.minimum());
    s.update(4, 5);
    s.update(2, 4);
    expectEqual(5, s.current());
    expectEqual(5, s.maximum());
    expectEqual(3, s.minimum());
}
