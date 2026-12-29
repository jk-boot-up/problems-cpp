#pragma once

#include <iterator>
#include <map>
#include <vector>

class FlowersInFullBloom {
public:
    std::vector<int> fullBloomFlowers(const std::vector<std::vector<int>>& flowers, const std::vector<int>& people) {
        std::map<int, int> open = {{0, 0}};  // time -> change, then the number of open flowers from that time on
        for (const std::vector<int>& f : flowers) {
            ++open[f[0]];
            --open[f[1] + 1];
        }
        int sum = 0;
        for (auto& [time, value] : open) value = sum += value;
        std::vector<int> answer;
        for (int arrival : people) answer.push_back(std::prev(open.upper_bound(arrival))->second);
        return answer;
    }
};
