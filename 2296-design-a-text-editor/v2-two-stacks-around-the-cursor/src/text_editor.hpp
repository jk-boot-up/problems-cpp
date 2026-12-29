#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class TextEditor {
    std::string left;  // right is reversed
    std::string right;

public:
    TextEditor() {}

    void addText(const std::string& text) { left += text; }

    int deleteText(int k) {
        int n = std::min(k, static_cast<int>(left.size()));
        left.resize(std::ssize(left) - n);
        return n;
    }

    std::string cursorLeft(int k) {
        move(left, right, k);
        return tail();
    }

    std::string cursorRight(int k) {
        move(right, left, k);
        return tail();
    }

private:
    void move(std::string& from, std::string& to, int k) {
        for (; k > 0 && !from.empty(); --k) {
            to += from.back();
            from.pop_back();
        }
    }

    std::string tail() { return left.substr(std::max(0, static_cast<int>(left.size()) - 10)); }
};
