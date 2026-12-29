#pragma once

#include <algorithm>
#include <string>
#include <vector>

class PartitionLabels {
public:
    std::vector<int> partitionLabels(const std::string& s) {
        std::vector<std::vector<int>> areas;
        for (char c = 'a'; c <= 'z'; ++c)
            if (static_cast<int>(s.find(c)) >= 0)
                areas.push_back({static_cast<int>(s.find(c)), static_cast<int>(s.rfind(c))});
        std::stable_sort(areas.begin(), areas.end(),
                         [](const std::vector<int>& a, const std::vector<int>& b) { return a[0] < b[0]; });
        std::vector<int> sizes;
        int start = 0, end = areas.front()[1];
        for (const std::vector<int>& area : areas) {
            if (area[0] > end) {
                sizes.push_back(end - start + 1);
                start = area[0];
            }
            end = std::max(end, area[1]);
        }
        sizes.push_back(end - start + 1);
        return sizes;
    }
};
