#include "../src/text_editor.hpp"

#include "check.hpp"

TEST(examples) {
    TextEditor e;
    e.addText("leetcode");
    expectEqual(4, e.deleteText(4));
    e.addText("practice");
    expectEqual("etpractice", e.cursorRight(3));
    expectEqual("leet", e.cursorLeft(8));
    expectEqual(4, e.deleteText(10));
    expectEqual("", e.cursorLeft(2));
    expectEqual("practi", e.cursorRight(6));
}
