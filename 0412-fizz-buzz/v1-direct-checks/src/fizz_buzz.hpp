#pragma once

#include <string>
#include <vector>

class FizzBuzz {
public:
    std::vector<std::string> fizzBuzz(int n) {
        std::vector<std::string> out;
        for (int i = 1; i <= n; ++i) {
            std::string s = (i % 3 == 0 ? std::string("Fizz") : "") + (i % 5 == 0 ? std::string("Buzz") : "");
            out.push_back(s.empty() ? std::to_string(i) : s);
        }
        return out;
    }
};
