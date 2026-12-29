#include "../src/subdomain_visits.hpp"

#include <iterator>
#include <set>
#include <string>
#include <vector>

#include "check.hpp"

static SubdomainVisits solution;

static std::set<std::string> visits(const std::vector<std::string>& in) {
    std::vector<std::string> out = solution.subdomainVisits(in);
    std::set<std::string> set = asSet(out);
    expectEqual(static_cast<int>(out.size()), std::ssize(set));
    return set;
}

TEST(examples) {
    expectEqual(std::set<std::string>{"9001 leetcode.com", "9001 discuss.leetcode.com", "9001 com"},
                visits({"9001 discuss.leetcode.com"}));
    expectEqual(std::set<std::string>{"901 mail.com", "50 yahoo.com", "900 google.mail.com", "5 wiki.org", "5 org",
                                      "1 intel.mail.com", "951 com"},
                visits({"900 google.mail.com", "50 yahoo.com", "1 intel.mail.com", "5 wiki.org"}));
}
