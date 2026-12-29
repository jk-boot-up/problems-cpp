#pragma once

#include <iterator>
#include <vector>

class FourIntervals {
    long long bestWeight = 0;
    std::vector<int> best;

public:
    std::vector<int> maximumWeight(const std::vector<std::vector<int>>& intervals) {
        bestWeight = 0;
        best = {};
        std::vector<int> picks;
        choose(intervals, 0, picks, 0);
        return best;
    }

private:
    void choose(const std::vector<std::vector<int>>& intervals, int from, std::vector<int>& picks, long long weight) {
        if (weight > bestWeight) {
            bestWeight = weight;
            best = picks;
        }
        if (std::ssize(picks) == 4) return;
        for (int i = from; i < std::ssize(intervals); ++i) {
            const std::vector<int>& next = intervals[i];
            bool free = true;
            for (int p : picks) free &= intervals[p][1] < next[0] || next[1] < intervals[p][0];
            if (!free) continue;
            picks.push_back(i);
            choose(intervals, i + 1, picks, weight + next[2]);
            picks.pop_back();
        }
    }
};
