#pragma once

#include <iterator>
#include <string>
#include <vector>

class MaximumSwap {
public:
    int maximumSwap(int num) {
        std::string d = std::to_string(num);
        std::vector<int> last(10);
        for (int i = 0; i < std::ssize(d); ++i) last[d[i] - '0'] = i;
        for (int i = 0; i < std::ssize(d); ++i) {
            for (int big = 9; big > d[i] - '0'; --big) {
                if (last[big] <= i) continue;
                d[last[big]] = d[i];
                d[i] = static_cast<char>('0' + big);
                return std::stoi(d);
            }
        }
        return num;
    }
};
