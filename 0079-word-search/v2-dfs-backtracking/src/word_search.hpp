#pragma once

#include <iterator>
#include <string>
#include <vector>

class WordSearch {
public:
    bool exist(std::vector<std::string> board, const std::string& word) {
        for (int r = 0; r < std::ssize(board); ++r) {
            for (int c = 0; c < std::ssize(board[0]); ++c) {
                if (dfs(board, r, c, word, 0)) return true;
            }
        }
        return false;
    }

private:
    bool dfs(std::vector<std::string>& b, int r, int c, const std::string& word, int i) {
        if (i == std::ssize(word)) return true;
        if (r < 0 || c < 0 || r >= std::ssize(b) || c >= std::ssize(b[0]) || b[r][c] != word[i]) return false;
        char ch = b[r][c];
        b[r][c] = '#';
        bool found = dfs(b, r + 1, c, word, i + 1) || dfs(b, r - 1, c, word, i + 1) || dfs(b, r, c + 1, word, i + 1) ||
                     dfs(b, r, c - 1, word, i + 1);
        b[r][c] = ch;
        return found;
    }
};
