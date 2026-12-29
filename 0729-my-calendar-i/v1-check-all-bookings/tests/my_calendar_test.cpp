#include "../src/my_calendar.hpp"

#include "check.hpp"

TEST(examples) {
    MyCalendar c;
    expectTrue(c.book(10, 20));
    expectFalse(c.book(15, 25));
    expectTrue(c.book(20, 30));
    expectFalse(c.book(5, 40));
    expectFalse(c.book(22, 25));
    expectTrue(c.book(5, 10));
}
