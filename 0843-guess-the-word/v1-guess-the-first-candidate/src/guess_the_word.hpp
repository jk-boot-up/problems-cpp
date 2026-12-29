#pragma once

#include <functional>
#include <string>
#include <vector>

class GuessTheWord {
public:
    /** Given by LeetCode: how many letters of the word are in the right place. */
    using Master = std::function<int(const std::string&)>;

    void findSecretWord(const std::vector<std::string>& words, const Master& guess) {
        std::vector<std::string> left = words;
        while (!left.empty()) {
            const std::string word = left.front();
            int answer = guess(word);
            if (answer == 6) return;
            std::erase_if(left, [&](const std::string& w) { return matches(w, word) != answer; });
        }
    }

private:
    static int matches(const std::string& a, const std::string& b) {
        int m = 0;
        for (int i = 0; i < 6; ++i) {
            if (a[i] == b[i]) ++m;
        }
        return m;
    }
};
