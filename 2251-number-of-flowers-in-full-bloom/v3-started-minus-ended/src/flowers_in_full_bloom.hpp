#pragma once

#include <algorithm>
#include <iterator>
#include <numeric>
#include <vector>

class FlowersInFullBloom {
public:
    std::vector<int> fullBloomFlowers(const std::vector<std::vector<int>>& flowers, const std::vector<int>& people) {
        int n = std::ssize(flowers);
        std::vector<int> starts(n);
        std::vector<int> ends(n);
        for (int i = 0; i < n; ++i) {
            starts[i] = flowers[i][0];
            ends[i] = flowers[i][1];
        }
        std::sort(starts.begin(), starts.end());
        std::sort(ends.begin(), ends.end());
        std::vector<int> answer(people.size());
        for (int j = 0; j < std::ssize(people); ++j) answer[j] = below(starts, people[j] + 1) - below(ends, people[j]);
        return answer;
    }

private:
    /** How many values are smaller than x. */
    int below(const std::vector<int>& sorted, int x) {
        int lo = 0, hi = std::ssize(sorted);
        while (lo < hi) {
            int mid = std::midpoint(lo, hi);
            if (sorted[mid] < x) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
};
