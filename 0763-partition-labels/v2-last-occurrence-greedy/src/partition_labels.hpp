#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class PartitionLabels {
public:
    std::vector<int> partitionLabels(const std::string& s) {
        std::vector<int> last(26);
        for (int i = 0; i < std::ssize(s); ++i) last[s[i] - 'a'] = i;
        std::vector<int> sizes;
        int start = 0, end = 0;
        for (int i = 0; i < std::ssize(s); ++i) {
            end = std::max(end, last[s[i] - 'a']);
            if (i == end) {
                sizes.push_back(end - start + 1);
                start = i + 1;
            }
        }
        return sizes;
    }
};
