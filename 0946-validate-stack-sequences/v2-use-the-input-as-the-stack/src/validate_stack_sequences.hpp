#pragma once

#include <vector>

class ValidateStackSequences {
public:
    bool validateStackSequences(std::vector<int> pushed, const std::vector<int>& popped) {
        int size = 0, next = 0;
        for (int x : pushed) {
            pushed[size++] = x;
            while (size > 0 && pushed[size - 1] == popped[next]) {
                --size;
                ++next;
            }
        }
        return size == 0;
    }
};
