#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class ExamConfusion {
public:
    int maxConsecutiveAnswers(const std::string& answerKey, int k) {
        int best = 0;
        for (int from = 0; from < std::ssize(answerKey); ++from) {
            int trues = 0, falses = 0;
            for (int i = from; i < std::ssize(answerKey); ++i) {
                if (answerKey[i] == 'T') ++trues;
                else ++falses;
                if (std::min(trues, falses) > k) break;
                best = std::max(best, i - from + 1);
            }
        }
        return best;
    }
};
