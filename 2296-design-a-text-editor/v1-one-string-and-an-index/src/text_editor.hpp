#pragma once

#include <algorithm>
#include <iterator>
#include <string>

class TextEditor {
    std::string text;
    int cursor = 0;

public:
    TextEditor() {}

    void addText(const std::string& s) {
        text.insert(cursor, s);
        cursor += std::ssize(s);
    }

    int deleteText(int k) {
        int from = std::max(0, cursor - k), deleted = cursor - from;
        text.erase(from, cursor - from);
        cursor = from;
        return deleted;
    }

    std::string cursorLeft(int k) {
        cursor = std::max(0, cursor - k);
        return text.substr(std::max(0, cursor - 10), cursor - std::max(0, cursor - 10));
    }

    std::string cursorRight(int k) {
        cursor = std::min(static_cast<int>(text.size()), cursor + k);
        return text.substr(std::max(0, cursor - 10), cursor - std::max(0, cursor - 10));
    }
};
