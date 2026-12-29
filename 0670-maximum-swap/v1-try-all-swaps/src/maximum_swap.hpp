#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <utility>

class MaximumSwap {
public:
    int maximumSwap(int num) {
        std::string d = std::to_string(num);
        int best = num;
        for (int i = 0; i < std::ssize(d); ++i) {
            for (int j = i + 1; j < std::ssize(d); ++j) {
                swap(d, i, j);
                best = std::max(best, std::stoi(d));
                swap(d, i, j);
            }
        }
        return best;
    }

private:
    void swap(std::string& d, int i, int j) { std::swap(d[i], d[j]); }
};
