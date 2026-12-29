#pragma once

#include <regex>
#include <string>

class CountAndSay {
public:
    std::string countAndSay(int n) {
        if (n == 1) return "1";
        static const std::regex run(R"((.)\1*)");
        std::string previous = countAndSay(n - 1), out;
        for (std::sregex_iterator match(previous.begin(), previous.end(), run), end; match != end; ++match) {
            out += std::to_string(match->length()) + match->str(1);
        }
        return out;
    }
};
