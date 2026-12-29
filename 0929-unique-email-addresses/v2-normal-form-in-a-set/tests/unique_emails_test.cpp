#include "../src/unique_emails.hpp"

#include "check.hpp"

static UniqueEmails solution;

TEST(examples) {
    expectEqual(2, solution.numUniqueEmails({"test.email+alex@leetcode.com", "test.e.mail+bob.cathy@leetcode.com",
                                             "testemail+david@lee.tcode.com"}));
    expectEqual(3, solution.numUniqueEmails({"a@leetcode.com", "b@leetcode.com", "c@leetcode.com"}));
    expectEqual(1, solution.numUniqueEmails({"a.b@x.com", "ab+@x.com", "a.b.+c.d@x.com"}));
}
