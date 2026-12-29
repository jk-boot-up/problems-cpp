#pragma once

#include <iterator>
#include <string>
#include <vector>

class FrequencySort {
public:
    std::string frequencySort(const std::string& s) {
        std::vector<int> count(128);
        for (char c : s) ++count[c];
        std::vector<std::string> buckets(s.size() + 1);  // buckets[f]: the characters that occur f times
        for (int c = 0; c < 128; ++c) {
            if (count[c] > 0) buckets[count[c]] += static_cast<char>(c);
        }
        std::string out;
        for (int f = std::ssize(s); f > 0; --f) {
            for (char c : buckets[f]) out.append(f, c);
        }
        return out;
    }
};
