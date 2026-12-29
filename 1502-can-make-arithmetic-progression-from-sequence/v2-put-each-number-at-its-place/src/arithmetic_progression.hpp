#pragma once

#include <algorithm>
#include <iterator>
#include <utility>
#include <vector>

class ArithmeticProgression {
public:
    bool canMakeArithmeticProgression(std::vector<int> arr) {
        int n = std::ssize(arr), min = arr[0], max = arr[0];
        for (int x : arr) {
            min = std::min(min, x);
            max = std::max(max, x);
        }
        if (min == max) return true;
        if ((max - min) % (n - 1) != 0) return false;
        int step = (max - min) / (n - 1);
        for (int i = 0; i < n;) {
            if ((arr[i] - min) % step != 0) return false;
            int place = (arr[i] - min) / step;
            if (place == i) {
                ++i;
                continue;
            }
            if (arr[place] == arr[i]) return false;
            std::swap(arr[place], arr[i]);
        }
        return true;
    }
};
