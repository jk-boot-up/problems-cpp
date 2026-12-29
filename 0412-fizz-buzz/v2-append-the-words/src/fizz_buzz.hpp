#pragma once

#include <iterator>
#include <string>
#include <vector>

class FizzBuzz {
    inline static const std::vector<int> DIVISORS = {3, 5};
    inline static const std::vector<std::string> WORDS = {"Fizz", "Buzz"};

public:
    std::vector<std::string> fizzBuzz(int n) {
        std::vector<std::string> out;
        for (int i = 1; i <= n; ++i) {
            std::string text;
            for (int k = 0; k < std::ssize(DIVISORS); ++k)
                if (i % DIVISORS[k] == 0) text += WORDS[k];
            out.push_back(text.empty() ? std::to_string(i) : text);
        }
        return out;
    }
};
