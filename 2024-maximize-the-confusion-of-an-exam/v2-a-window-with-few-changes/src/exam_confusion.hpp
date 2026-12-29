#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class ExamConfusion {
public:
    int maxConsecutiveAnswers(const std::string& answerKey, int k) {
        int trues = 0, falses = 0, from = 0, best = 0;
        for (int i = 0; i < std::ssize(answerKey); ++i) {
            if (answerKey[i] == 'T') ++trues;
            else ++falses;
            while (std::min(trues, falses) > k) {
                if (answerKey[from++] == 'T') --trues;
                else --falses;
            }
            best = std::max(best, i - from + 1);
        }
        return best;
    }
};
