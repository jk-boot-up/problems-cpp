#pragma once

#include <iterator>
#include <string>

class StepsToOne {
public:
    int numSteps(const std::string& s) {
        std::string b = s;
        int steps = 0;
        for (; std::ssize(b) > 1; ++steps) {
            if (b.back() == '0') {
                b.pop_back();
                continue;
            }
            int i = std::ssize(b) - 1;
            while (i >= 0 && b[i] == '1') b[i--] = '0';
            if (i >= 0) b[i] = '1';
            else b.insert(b.begin(), '1');
        }
        return steps;
    }
};
