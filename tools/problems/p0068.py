"""68. Text Justification"""

PROBLEM = dict(
    num=68,
    slug='text-justification',
    title='Text Justification',
    diff='Hard',
    topic='Array / String',
    spec=r"""
Given `words` and a width `maxWidth`, format the text so that every line has exactly `maxWidth` characters and is fully justified.
* Pack as many words as fit on each line (greedy), with at least one space between words.
* Spread extra spaces as evenly as possible between words; if they don't divide evenly, the **left** gaps get more.
* The **last line**, and any line with a single word, is left-justified and padded with spaces on the right.

**Example**
```
Input:  words = ["This","is","an","example","of","text","justification."], maxWidth = 16
Output: ["This    is    an",
         "example  of text",
         "justification.  "]
```

**Constraints**
* `1 <= words.length <= 300`, `1 <= words[i].length <= 20`
* `words[i].length <= maxWidth <= 100`
""",
    test=r"""
static TextJustification solution;

TEST(example1) {
    std::vector<std::string> words = {"This", "is", "an", "example", "of", "text", "justification."};
    expectEqual({"This    is    an", "example  of text", "justification.  "}, solution.fullJustify(words, 16));
}

TEST(lastLineLeftJustified) {
    std::vector<std::string> words = {"What", "must", "be", "acknowledgment", "shall", "be"};
    expectEqual({"What   must   be", "acknowledgment  ", "shall be        "}, solution.fullJustify(words, 16));
}

TEST(singleWord) { expectEqual({"hi   "}, solution.fullJustify({"hi"}, 5)); }
""",
    versions=[
        dict(
            name='Hand out spaces one by one',
            idea='Append single spaces to the words in turn until the line is full.',
            approach=r"""
**Round robin.** Collect the words of a line. For a full line, go around all words except the last and append one space each time. The left gaps automatically get the extra ones, without a division. The last line and lines with one word are filled at the end.

* Time: **O(L)** — one step per character of the output.
* Space: **O(maxWidth)** — the words of one line.
""",
            code=r"""
class TextJustification {
public:
    std::vector<std::string> fullJustify(const std::vector<std::string>& words, int maxWidth) {
        std::vector<std::string> lines;
        std::vector<std::string> line;
        int letters = 0;
        for (const std::string& word : words) {
            if (letters + std::ssize(line) + std::ssize(word) > maxWidth) {
                int gaps = std::max(1, static_cast<int>(line.size()) - 1);
                for (int i = 0; i < maxWidth - letters; ++i) line[i % gaps] += ' ';
                lines.push_back(join(line, ""));
                line.clear();
                letters = 0;
            }
            line.push_back(word);
            letters += std::ssize(word);
        }
        std::string last = join(line, " ");
        last.resize(maxWidth, ' ');
        lines.push_back(last);
        return lines;
    }
};
""",
            tc='n',
            sc='n',
            trace=r"""
function run(W, w) {
  const O = []; let L = [], n = 0; const D = x => x.replaceAll(' ', '·'); A.step(`Lines of width ${w}. A dot shows a space.`, A.arr('words', W)); W.forEach((x, k) => { if (n + L.length + x.length > w) { const g = Math.max(1, L.length - 1), f = w - n; A.step(`"${x}" does not fit. Hand out ${f} space${f === 1 ? '' : 's'} to ${g} gap${g > 1 ? 's' : ''}.`, A.arr('line', L, { noIdx: true })); for (let i = 0; i < f; i++) L[i % g] += ' '; O.push(L.join('')); A.step('The line is full.', A.arr('line', L.map(D), { noIdx: true }), A.arr('lines', O.map(D), { hl: { [O.length - 1]: 'ok' } })); L = []; n = 0; } L.push(x); n += x.length; A.step(`Add "${x}".`, A.arr('words', W, { hl: { [k]: 'cur' } }), A.arr('line', L, { noIdx: true })); }); O.push(L.join(' ').padEnd(w)); A.step('The last line is aligned to the left.', A.arr('Result', O.map(D)));
}
A.scenario('Three lines', 'maxWidth = 16', () => run(['This', 'is', 'an', 'example', 'of', 'text', 'justification.'], 16));
A.scenario('Single long word', 'maxWidth = 12', () => run(['to', 'acknowledge', 'it', 'all'], 12));
""",
        ),
        dict(
            name='Greedy line packing',
            idea='Greedily pack words per line, then spread the spare spaces across gaps, giving the extra ones to the leftmost gaps.',
            approach=r"""
**Greedy lines + space distribution.** Starting at word `i`, extend `j` while `lettersLength + (j - i) <= maxWidth`.
For a normal line with `gaps = j - i - 1`, total spaces = `maxWidth - letters`; each gap gets `spaces / gaps` and the first
`spaces % gaps` gaps get one more. The last line and single-word lines are joined with one space and right-padded.

* Time: **O(L)** — L is the total number of output characters (lines × maxWidth); each is written once.
* Space: **O(maxWidth)** — the builder for the current line, apart from the output.
""",
            code=r"""
class TextJustification {
public:
    std::vector<std::string> fullJustify(const std::vector<std::string>& words, int maxWidth) {
        std::vector<std::string> lines;
        int i = 0;
        while (i < std::ssize(words)) {
            int j = i, letters = 0;
            while (j < std::ssize(words) && letters + std::ssize(words[j]) + (j - i) <= maxWidth) {
                letters += std::ssize(words[j]);
                ++j;
            }
            std::string sb;
            int gaps = j - i - 1;
            if (j == std::ssize(words) || gaps == 0) {
                for (int k = i; k < j; ++k) {
                    if (k > i) sb += ' ';
                    sb += words[k];
                }
                sb += std::string(maxWidth - std::ssize(sb), ' ');
            } else {
                int spaces = maxWidth - letters;
                for (int k = i; k < j; ++k) {
                    sb += words[k];
                    if (k < j - 1) {
                        int g = k - i;
                        sb += std::string(spaces / gaps + (g < spaces % gaps ? 1 : 0), ' ');
                    }
                }
            }
            lines.push_back(sb);
            i = j;
        }
        return lines;
    }
};
""",
            trace=r"""
function run(words, W) {
  const lines = [];
  let i = 0;
  A.step(`Pack words greedily into lines of width ${W}, then spread the leftover spaces.`, A.arr('words', words));
  while (i < words.length) {
    let j = i, letters = 0;
    while (j < words.length && letters + words[j].length + (j - i) <= W) { letters += words[j].length; j++; }
    const hl = words.map((_, t) => [t, t < i ? 'dim' : t < j ? 'sel' : '']);
    A.step(`Words ${i} to ${j - 1} fit: ${letters} letters plus at least ${j - i - 1} single spaces is at most ${W}.${j < words.length ? ` Adding "${words[j]}" would overflow.` : ''}`, A.arr('words', words, { hl }));
    const gaps = j - i - 1;
    let line;
    if (j === words.length || gaps === 0) {
      line = words.slice(i, j).join(' '); line += ' '.repeat(W - line.length);
      A.step(j === words.length ? 'This is the last line, so it is left-justified and padded on the right.' : 'A single word on a line is padded on the right.', A.chars('line', line.replace(/ /g, '·'), { noIdx: true, hl: [...line].map((c, t) => [t, c === ' ' ? 'alt' : 'ok']) }));
    } else {
      const sp = W - letters, base = Math.floor(sp / gaps), extra = sp % gaps;
      line = '';
      for (let k = i; k < j; k++) { line += words[k]; if (k < j - 1) line += ' '.repeat(base + (k - i < extra ? 1 : 0)); }
      A.step(`${sp} spaces across ${gaps} gaps: each gets ${base}${extra ? `, and the first ${extra} get one extra` : ''}.`, A.chars('line', line.replace(/ /g, '·'), { noIdx: true, hl: [...line].map((c, t) => [t, c === ' ' ? 'alt' : 'ok']) }));
    }
    lines.push(line); i = j;
  }
  A.step('All lines are exactly the same width.', A.grid('output', lines.map(l => [...l].map(c => (c === ' ' ? '·' : c)))));
}
A.scenario('Classic example', 'maxWidth = 16', () => run(['This', 'is', 'an', 'example', 'of', 'text', 'justification.'], 16));
A.scenario('Single long word', 'maxWidth = 12', () => run(['to', 'acknowledge', 'it', 'all'], 12));
""",
        ),
    ],
)
