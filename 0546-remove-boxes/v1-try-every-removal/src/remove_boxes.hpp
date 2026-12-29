#pragma once

#include <algorithm>
#include <iterator>
#include <vector>

class RemoveBoxes {
public:
    int removeBoxes(const std::vector<int>& boxes) {
        int best = 0;
        for (int i = 0, j; i < std::ssize(boxes); i = j) {
            j = i;
            while (j < std::ssize(boxes) && boxes[j] == boxes[i]) ++j;
            std::vector<int> rest(std::ssize(boxes) - (j - i));
            std::copy_n(boxes.begin(), i, rest.begin());
            std::copy_n(boxes.begin() + j, std::ssize(boxes) - j, rest.begin() + i);
            best = std::max(best, (j - i) * (j - i) + removeBoxes(rest));
        }
        return best;
    }
};
