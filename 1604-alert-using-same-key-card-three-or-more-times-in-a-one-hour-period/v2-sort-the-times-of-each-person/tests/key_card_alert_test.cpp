#include "../src/key_card_alert.hpp"

#include "check.hpp"

static KeyCardAlert solution;

TEST(examples) {
    expectEqual({"daniel"}, solution.alertNames({"daniel", "daniel", "daniel", "luis", "luis", "luis", "luis"},
                                                {"10:00", "10:40", "11:00", "09:00", "11:00", "13:00", "15:00"}));
    expectEqual({"bob"}, solution.alertNames({"alice", "alice", "alice", "bob", "bob", "bob", "bob"},
                                             {"12:01", "12:00", "18:00", "21:00", "21:20", "21:30", "23:00"}));
    expectEqual({}, solution.alertNames({"john", "john", "john"}, {"23:58", "23:59", "00:01"}));
    expectEqual({"a", "b"}, solution.alertNames({"b", "b", "b", "a", "a", "a"},
                                                {"01:00", "01:10", "01:20", "05:00", "05:01", "06:00"}));
}
