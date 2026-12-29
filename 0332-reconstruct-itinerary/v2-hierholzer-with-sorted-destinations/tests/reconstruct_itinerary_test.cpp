#include "../src/reconstruct_itinerary.hpp"

#include "check.hpp"

static ReconstructItinerary solution;

TEST(examples) {
    expectEqual({"JFK", "MUC", "LHR", "SFO", "SJC"},
                solution.findItinerary({{"MUC", "LHR"}, {"JFK", "MUC"}, {"SFO", "SJC"}, {"LHR", "SFO"}}));
    expectEqual(
        {"JFK", "ATL", "JFK", "SFO", "ATL", "SFO"},
        solution.findItinerary({{"JFK", "SFO"}, {"JFK", "ATL"}, {"SFO", "ATL"}, {"ATL", "JFK"}, {"ATL", "SFO"}}));
}

TEST(deadEndFirst) {
    expectEqual({"JFK", "NRT", "JFK", "KUL"}, solution.findItinerary({{"JFK", "KUL"}, {"JFK", "NRT"}, {"NRT", "JFK"}}));
}
