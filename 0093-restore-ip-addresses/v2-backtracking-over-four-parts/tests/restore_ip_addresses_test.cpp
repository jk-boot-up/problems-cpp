#include "../src/restore_ip_addresses.hpp"

#include "check.hpp"

static RestoreIPAddresses solution;

TEST(examples) {
    expectEqual({"255.255.11.135", "255.255.111.35"}, solution.restoreIpAddresses("25525511135"));
    expectEqual({"0.0.0.0"}, solution.restoreIpAddresses("0000"));
    expectEqual({"1.0.10.23", "1.0.102.3", "10.1.0.23", "10.10.2.3", "101.0.2.3"},
                solution.restoreIpAddresses("101023"));
}
