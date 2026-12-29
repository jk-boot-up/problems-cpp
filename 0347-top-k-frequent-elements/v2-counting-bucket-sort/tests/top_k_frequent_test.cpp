#include "../src/top_k_frequent.hpp"

#include <set>
#include <vector>

#include "check.hpp"

static TopKFrequent solution;

static std::set<int> set(const std::vector<int>& a) {
    std::set<int> s;
    for (int x : a) s.insert(x);
    return s;
}

TEST(examples) {
    expectEqual(std::set<int>{1, 2}, set(solution.topKFrequent({1, 1, 1, 2, 2, 3}, 2)));
    expectEqual(std::set<int>{1}, set(solution.topKFrequent({1}, 1)));
}

TEST(negatives) { expectEqual(std::set<int>{-1, 2}, set(solution.topKFrequent({4, -1, -1, 2, -1, 2, 3}, 2))); }
