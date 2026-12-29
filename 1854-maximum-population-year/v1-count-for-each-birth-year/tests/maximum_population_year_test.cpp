#include "../src/maximum_population_year.hpp"

#include "check.hpp"

static MaximumPopulationYear solution;

TEST(examples) {
    expectEqual(1993, solution.maximumPopulation({{1993, 1999}, {2000, 2010}}));
    expectEqual(1960, solution.maximumPopulation({{1950, 1961}, {1960, 1971}, {1970, 1981}}));
    expectEqual(1950, solution.maximumPopulation({{1950, 2050}}));
}
