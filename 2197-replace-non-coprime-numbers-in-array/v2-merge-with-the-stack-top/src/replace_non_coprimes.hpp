#pragma once

#include <vector>

class ReplaceNonCoprimes {
public:
    std::vector<int> replaceNonCoprimes(const std::vector<int>& nums) {
        std::vector<int> stack;
        for (int x : nums) {
            while (!stack.empty()) {
                int gcd = this->gcd(stack.back(), x);
                if (gcd == 1) break;
                x = stack.back() / gcd * x;
                stack.pop_back();
            }
            stack.push_back(x);
        }
        return stack;
    }

private:
    int gcd(int a, int b) { return b == 0 ? a : gcd(b, a % b); }
};
