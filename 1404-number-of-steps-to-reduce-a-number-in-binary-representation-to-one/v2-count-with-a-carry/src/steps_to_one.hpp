#pragma once

#include <iterator>
#include <string>

class StepsToOne {
public:
    int numSteps(const std::string& s) {
        int steps = 0, carry = 0;
        for (int i = std::ssize(s) - 1; i > 0; --i) {
            if (s[i] - '0' + carry == 1) {
                steps += 2;
                carry = 1;
            } else ++steps;
        }
        return steps + carry;
    }
};
