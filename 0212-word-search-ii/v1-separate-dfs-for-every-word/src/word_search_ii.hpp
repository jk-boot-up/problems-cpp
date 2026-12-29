#pragma once

#include <algorithm>
#include <iterator>
#include <string>
#include <vector>

class WordSearchII {
public:
    std::vector<std::string> findWords(std::vector<std::string> board, const std::vector<std::string>& words) {
        std::vector<std::string> found;
        for (const std::string& w : words) {
            if (exists(board, w) && !(std::find(found.begin(), found.end(), w) != found.end())) found.push_back(w);
        }
        return found;
    }

private:
    bool exists(std::vector<std::string>& board, const std::string& word) {
        for (int r = 0; r < std::ssize(board); ++r) {
            for (int c = 0; c < std::ssize(board[0]); ++c) {
                if (dfs(board, r, c, word, 0)) return true;
            }
        }
        return false;
    }

    bool dfs(std::vector<std::string>& board, int r, int c, const std::string& word, int i) {
        if (i == std::ssize(word)) return true;
        if (r < 0 || c < 0 || r >= std::ssize(board) || c >= std::ssize(board[0]) || board[r][c] != word[i])
            return false;
        char ch = board[r][c];
        board[r][c] = '#';
        bool ok = dfs(board, r + 1, c, word, i + 1) || dfs(board, r - 1, c, word, i + 1) ||
                  dfs(board, r, c + 1, word, i + 1) || dfs(board, r, c - 1, word, i + 1);
        board[r][c] = ch;
        return ok;
    }
};
