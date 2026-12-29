#include "../src/people_aware_of_secret.hpp"

#include "check.hpp"

static PeopleAwareOfSecret solution;

TEST(examples) {
    expectEqual(5, solution.peopleAwareOfSecret(6, 2, 4));
    expectEqual(6, solution.peopleAwareOfSecret(4, 1, 3));
    expectEqual(653668527, solution.peopleAwareOfSecret(684, 18, 496));
}
