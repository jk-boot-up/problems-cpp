"""The step-by-step guides on how to run the projects, HOW_TO_RUN.md, .html and .pdf.

A guide is written once, as a list of blocks, and then rendered in each of the three formats:
    ("h1" | "h2" | "p", text), ("list", [text, ...]), ("sh" | "cpp" | "out", code)
Texts may contain `code`, **bold** and [links](target). The PDF writer uses only the standard fonts of every PDF reader,
so it needs no library, and the files stay at a few kilobytes.
"""
import html
import re
import zlib

REPOSITORY = "https://github.com/jk-boot-up/problems-cpp.git"
INLINE = re.compile(r"`([^`]+)`|\*\*([^*]+)\*\*|\[([^\]]+)\]\(([^)]+)\)")
HASH_TESTS = "my_hash_map_test"
# These solutions are slow on purpose: they show what the better approaches save.
SLOW = {
    "0292-nim-game/v1-winning-positions-step-by-step",
    "1648-sell-diminishing-valued-colored-balls/v1-sell-one-ball-at-a-time",
}


# ---------------------------------------------------------------- contents

def requirements():
    return [
        ("p", "You need a C++ compiler with C++20 support (GCC 11, Clang 14 or newer) and `make`. Nothing else has to be installed."),
        ("list", [
            "**macOS:** `xcode-select --install`",
            "**Ubuntu / Debian:** `sudo apt install g++ make`",
            "**Windows:** run `wsl --install` once, open Ubuntu, and continue there as on Ubuntu.",
        ]),
        ("p", "Check that both are available:"),
        ("sh", "c++ --version\nmake --version"),
    ]


def problems():
    return [
        ("list", [
            "**`c++: command not found` or `make: command not found`:** install the tools from step 1 and open a new terminal.",
            "**An error about `-std=c++20`, or `std::ssize` is unknown:** the compiler is too old. Name a newer one, "
            "for example `make clean` and then `make CXX=g++-13`.",
            "**`No rule to make target` or `No targets specified`:** the terminal is in the wrong folder. Go back to step 2.",
            "**A test says `FAILED`:** the line above it shows the file, the line, the expected and the actual value.",
        ]),
    ]


def expected_output(tests):
    """What `make` prints after compiling; tests maps the name of a test program to its source."""
    out = []
    for program, source in sorted(tests.items()):
        names = re.findall(r"^TEST\((\w+)\)", source, re.M)
        out += [f"{program}:"] + [f"  PASSED  {n}" for n in names] + [f"{len(names)} of {len(names)} tests passed"]
    return "\n".join(out)


def first_test(source):
    """The first test of a file, if it is short enough to serve as an example."""
    m = re.search(r"^TEST\(\w+\) \{(?:[^\n]*\}|.*?^\})$", source, re.M | re.S)
    return m[0] if m and m[0].count("\n") < 14 else None


def variant_guide(title, problem_dir, version_dir, name, tests, scenarios):
    """tests: name of each test program -> its source; the last one tests the solution."""
    main = next(t for t in tests if t != HASH_TESTS)
    compile_all = "\n".join(f"c++ -std=c++20 -O2 tests/{t}.cpp \\\n    -o build/{t}" for t in sorted(tests))
    slow = f"{problem_dir}/{version_dir}" in SLOW
    blocks = [
        ("h1", f"How to run: {title}"),
        ("p", f"**Version:** {version_dir.split('-')[0]}, {name}"),
        ("p", "This folder is a complete project of its own. Follow the steps from top to bottom; steps 5 to 8 are optional."),
        ("h2", "Step 1: Check the tools"), *requirements(),
        ("h2", "Step 2: Open the project folder"),
        ("p", "Get the collection once, if you do not have it yet:"),
        ("sh", f"git clone {REPOSITORY}\ncd problems-cpp"),
        ("p", "From the main folder of the collection, go to this project:"),
        ("sh", f"cd {problem_dir}\ncd {version_dir}"),
        ("h2", "Step 3: Build and run the tests"),
        ("sh", "make"),
        ("p", "The first run shows the compiler commands. After them, you should see:"),
        ("out", expected_output(tests)),
    ]
    if HASH_TESTS in tests:
        blocks.append(("p", f"`{HASH_TESTS}` tests the hash table that the solution uses; `{main}` tests the solution itself."))
    if slow:
        blocks.append(("p", "**This version is slow on purpose**, so the tests take several seconds or more."))
    blocks += [
        ("h2", "Step 4: Watch the animation"),
        ("p", "Open `animation/index.html` in a browser, by double click or with one of these commands:"),
        ("sh", "open animation/index.html        # macOS\nxdg-open animation/index.html    # Linux\nexplorer.exe animation           # Windows (WSL): opens the folder"),
        ("p", f"Choose the **Walkthrough** tab, pick {'one of the ' + str(scenarios) + ' scenarios' if scenarios > 1 else 'the scenario'} and press **Play**. "
              "It works offline. Space plays or pauses, the arrow keys go step by step, and N turns the voice on or off."),
        ("h2", "Step 5: Try your own input"),
        ("p", f"Open `tests/{main}.cpp`, add a test with a new name and your own values, and run `make` again."),
    ]
    example = first_test(tests[main])
    if example:
        blocks += [("p", "The first test of the file shows how it is done:"), ("cpp", example)]
    blocks += [
        ("h2", "Step 6: Look for memory errors"),
        ("p", "This runs the same tests with the address and undefined behaviour sanitizers:"),
        ("sh", "make sanitize"),
        ("p", "On Linux, this also reports memory that is never freed. On macOS, the sanitizers do not check for that."),
    ]
    if slow:
        blocks.append(("p", "For this slow version, it takes more than a minute."))
    blocks += [
        ("h2", "Step 7: Build in another way"),
        ("p", "With CMake 3.20 or newer (`brew install cmake` or `sudo apt install cmake`):"),
        ("sh", "cmake -B build\ncmake --build build\nctest --test-dir build --output-on-failure"),
        ("p", "Or with the compiler alone:"),
        ("sh", f"mkdir -p build\n{compile_all}\n" + "\n".join(f"./build/{t}" for t in sorted(tests))),
        ("h2", "Step 8: Clean up"),
        ("p", "This removes the `build` folder:"),
        ("sh", "make clean"),
        ("h2", "If something does not work"), *problems(),
    ]
    return blocks


def root_guide(problem_count, version_count):
    return [
        ("h1", "How to run the C++ LeetCode collection"),
        ("p", f"The collection has {problem_count:,} problems with {version_count:,} versions. Every version (`v1-…`, `v2-…`) is a project of its own and has "
              "its own guide, `HOW_TO_RUN.md`, `.html` and `.pdf`, with its exact commands and the output to expect. This guide shows how to run any of them."),
        ("h2", "Step 1: Check the tools"), *requirements(),
        ("h2", "Step 2: Get the collection"),
        ("sh", f"git clone {REPOSITORY}\ncd problems-cpp"),
        ("h2", "Step 3: Choose a problem"),
        ("p", "Open `index.html` in a browser. You can search it, filter it and follow the best order for learning. "
              "Each version links to its project and to its animation (the triangle)."),
        ("sh", "open index.html        # macOS\nxdg-open index.html    # Linux\nexplorer.exe .         # Windows (WSL): opens the folder"),
        ("h2", "Step 4: Run one version"),
        ("p", "Go to the folder of the version and start `make`. It builds and runs the tests:"),
        ("sh", "cd 0001-two-sum/v2-one-pass-hash-map\nmake"),
        ("p", "Every test is listed with `PASSED` or `FAILED`. Go back to the main folder:"),
        ("sh", "cd ../.."),
        ("h2", "Step 5: Run all versions of a problem"),
        ("p", "In the main folder, name one or more problems by their number (needs Python 3):"),
        ("sh", "make test ONLY='0001-*'\nmake test ONLY='0001-* 0015-*'"),
        ("p", "The last line shows how many projects passed, for example `2 of 2 projects passed`. The output of a project is shown only if it fails."),
        ("h2", "Step 6: Run everything"),
        ("sh", "make test"),
        ("p", "This takes about 20 minutes on a laptop with 8 cores. `make test JOBS=4` leaves some of them free."),
        ("h2", "Step 7: Look for memory errors"),
        ("p", "Run `make sanitize` in the folder of a version, or test whole problems from the main folder:"),
        ("sh", "python3 tools/test_all.py --target sanitize '0001-*'"),
        ("h2", "Step 8: Check the animations"),
        ("p", "To watch an animation, open `animation/index.html` of any version. To play all steps of several animations automatically, install Node.js and then Playwright once:"),
        ("sh", "npm install --no-save playwright\nnpx playwright install chromium\nnode tools/check_animations.js 0001-two-sum/v*"),
        ("h2", "Step 9: Change or add a problem"),
        ("p", "Edit its definition in `tools/problems/`, not the problem folder, and generate the projects again:"),
        ("sh", "python3 tools/generate.py 1\nmake test ONLY='0001-*'"),
        ("h2", "Step 10: Clean up"),
        ("p", "This removes the build output of all projects:"),
        ("sh", "make clean"),
        ("h2", "If something does not work"), *problems(),
    ]


# ---------------------------------------------------------------- Markdown and HTML

def to_md(blocks):
    out = []
    for kind, body in blocks:
        if kind == "list":
            out.append("\n".join(f"* {t}" for t in body))
        elif kind in ("h1", "h2"):
            out.append("#" * int(kind[1]) + " " + body)
        elif kind == "p":
            out.append(body)
        else:
            out.append(f"```{ {'sh': 'bash', 'cpp': 'cpp', 'out': 'text'}[kind]}\n{body}\n```")
    return "\n\n".join(out)


STYLE = """:root{color-scheme:light dark;--bg:#fff;--fg:#1d2433;--soft:#5b6579;--line:#d9dfeb;--code:#f2f5fb;--accent:#3257d6}
@media(prefers-color-scheme:dark){:root{--bg:#0f1524;--fg:#e6eaf4;--soft:#9aa6bd;--line:#2b3550;--code:#1a2338;--accent:#8aa5ff}}
body{margin:0 auto;padding:2rem 1.2rem 4rem;max-width:46rem;background:var(--bg);color:var(--fg);font:16px/1.6 system-ui,sans-serif}
h1{font-size:1.7rem;line-height:1.25}h2{margin-top:2.2rem;padding-top:1rem;border-top:1px solid var(--line);font-size:1.2rem}
code,pre{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:.9em;background:var(--code);border-radius:6px}
code{padding:.1em .35em}pre{padding:.8rem 1rem;overflow-x:auto;border:1px solid var(--line);line-height:1.5}pre code{padding:0;font-size:1em}
pre.sh{border-left:4px solid var(--accent)}a{color:var(--accent)}.formats{color:var(--soft)}
@media print{:root{color-scheme:light}pre{white-space:pre-wrap}}"""


def inline_html(t):
    def one(m):
        if m[1]:
            return f"<code>{html.escape(m[1])}</code>"
        if m[2]:
            return f"<strong>{inline_html(m[2])}</strong>"
        return f'<a href="{html.escape(m[4])}">{inline_html(m[3])}</a>'
    out, at = [], 0
    for m in INLINE.finditer(t):
        out += [html.escape(t[at:m.start()], quote=False), one(m)]
        at = m.end()
    return "".join(out) + html.escape(t[at:], quote=False)


def to_html(blocks):
    title = next(b for k, b in blocks if k == "h1")
    out = []
    for kind, body in blocks:
        if kind == "list":
            out.append("<ul>\n" + "\n".join(f"<li>{inline_html(t)}</li>" for t in body) + "\n</ul>")
        elif kind in ("h1", "h2", "p"):
            out.append(f"<{kind}>{inline_html(body)}</{kind}>")
        else:
            out.append(f'<pre class="{kind}"><code>{html.escape(body, quote=False)}</code></pre>')
        if kind == "h1":
            out.append('<p class="formats">Also as <a href="HOW_TO_RUN.pdf">PDF</a> and <a href="HOW_TO_RUN.md">Markdown</a></p>')
    return (f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f"<title>{html.escape(title)}</title>\n<style>\n{STYLE}\n</style>\n</head>\n<body>\n" + "\n".join(out) + "\n</body>\n</html>")


# ---------------------------------------------------------------- PDF

HELVETICA = [int(w) for w in (  # widths of the characters 32 to 126, in thousandths of the font size
    "278 278 355 556 556 889 667 191 333 333 389 584 278 333 278 278 556 556 556 556 556 556 556 556 556 556 278 278 584 584 584 556 "
    "1015 667 667 722 722 667 611 778 722 278 500 667 556 833 722 778 667 778 722 667 611 722 667 944 667 667 611 278 278 278 469 556 "
    "333 556 556 500 556 556 278 556 556 222 222 500 222 833 556 556 556 556 333 500 278 556 500 722 500 500 500 334 260 334 584").split()]
WIDTH, HEIGHT, MARGIN = 595, 842, 54
FONTS = {"text": "F1", "bold": "F2", "code": "F3"}


def encode(t):
    """The bytes of a text in the encoding of the PDF fonts. Fails for characters that they do not have."""
    return t.replace("\u2212", "-").encode("cp1252")


def text_width(t, font, size):
    if font == "code":
        return 0.6 * size * len(t)
    w = sum(HELVETICA[ord(c) - 32] if 32 <= ord(c) < 127 else 1000 if c in "—…" else 600 for c in t)
    return w * size / 1000 * (1.08 if font == "bold" else 1)


def literal(t):
    return b"(" + re.sub(rb"([()\\])", rb"\\\1", encode(t)) + b")"


def runs(t, font="text"):
    """Splits a text with inline marks into (font, text)."""
    out, at = [], 0
    for m in INLINE.finditer(t):
        out.append((font, t[at:m.start()]))
        out += [("code", m[1])] if m[1] else runs(m[2], "bold") if m[2] else runs(m[3], font)
        at = m.end()
    return [r for r in out + [(font, t[at:])] if r[1]]


def wrap(t, size, width, font="text"):
    """The lines of a paragraph; each line is a list of (font, text)."""
    lines, line, used = [], [], 0
    for f, part in runs(t, font):
        s = size * 0.93 if f == "code" else size
        for word in re.findall(r"\s+|\S+", part):
            w = text_width(word, f, s)
            if used + w > width and used > 0 and not word.isspace():
                lines.append(line)
                line, used = [], 0
            if word.isspace() and not line:
                continue
            line.append((f, word))
            used += w
    return lines + [line] if line else lines


class Pages:
    def __init__(self):
        self.pages, self.y = [[]], HEIGHT - MARGIN

    def room(self, height):
        """Starts a new page if less than this height is left."""
        if self.y - height < MARGIN:
            self.pages.append([])
            self.y = HEIGHT - MARGIN

    def line(self, x, parts, size, leading, color=b"0.11 0.14 0.2"):
        self.room(leading)
        self.y -= leading
        ops = b"".join(b"/%s %.2f Tf %s Tj " % (FONTS[f].encode(), size * 0.93 if f == "code" and len(parts) > 1 else size, literal(t)) for f, t in parts)
        self.pages[-1].append(b"BT %s rg %.2f %.2f Td %sET" % (color, x, self.y + leading * 0.28, ops))

    def code(self, text, accent):
        size, leading, rows = 8.5, 12, []
        columns = int((WIDTH - 2 * MARGIN - 20) / (0.6 * size))
        for row in text.split("\n"):
            rows += [row[i:i + columns] for i in range(0, len(row), columns)] or [""]
        self.room(min(len(rows), 6) * leading + 12)
        while rows:
            fit = max(1, int((self.y - MARGIN - 12) / leading))
            now, rows = rows[:fit], rows[fit:]
            box = len(now) * leading + 10
            self.pages[-1].append(b"0.95 0.96 0.985 rg %d %.2f %d %.2f re f" % (MARGIN, self.y - box, WIDTH - 2 * MARGIN, box))
            if accent:
                self.pages[-1].append(b"0.2 0.34 0.84 rg %d %.2f 3 %.2f re f" % (MARGIN, self.y - box, box))
            self.y -= 5
            for row in now:
                self.line(MARGIN + 11, [("code", row)], size, leading)
            self.y -= 5
            if rows:
                self.pages.append([])
                self.y = HEIGHT - MARGIN
        self.y -= 8


def to_pdf(blocks):
    doc, width = Pages(), WIDTH - 2 * MARGIN
    for kind, body in blocks:
        if kind == "h1":
            for line in wrap(body, 18, width, "bold"):
                doc.line(MARGIN, line, 18, 24)
            doc.y -= 6
        elif kind == "h2":
            doc.room(90)  # keep a heading together with what follows
            doc.y -= 8
            doc.line(MARGIN, [("bold", body)], 13, 20, b"0.2 0.34 0.84")
            doc.y -= 3
        elif kind == "p":
            for line in wrap(body, 10.5, width):
                doc.line(MARGIN, line, 10.5, 15)
            doc.y -= 5
        elif kind == "list":
            for item in body:
                for i, line in enumerate(wrap(item, 10.5, width - 14)):
                    if i == 0:
                        doc.room(15)
                        doc.pages[-1].append(b"BT 0.2 0.34 0.84 rg /F1 10.5 Tf %d %.2f Td (\x95) Tj ET" % (MARGIN + 2, doc.y - 15 * 0.72))
                    doc.line(MARGIN + 14, line, 10.5, 15)
                doc.y -= 2
            doc.y -= 4
        else:
            doc.code(body, kind == "sh")

    title = next(b for k, b in blocks if k == "h1")
    count = len(doc.pages)
    objects = [b"<< /Type /Catalog /Pages 2 0 R /Lang (en) >>",
               b"<< /Type /Pages /Count %d /Kids [%s] >>" % (count, b" ".join(b"%d 0 R" % (7 + 2 * i) for i in range(count)))]
    objects += [b"<< /Type /Font /Subtype /Type1 /BaseFont /%s /Encoding /WinAnsiEncoding >>" % f for f in (b"Helvetica", b"Helvetica-Bold", b"Courier")]
    objects.append(b"<< /Title %s >>" % literal(title))
    for i, ops in enumerate(doc.pages):
        foot = f"Page {i + 1} of {count}"
        ops.append(b"BT 0.4 0.45 0.55 rg /F1 8.5 Tf %.2f 30 Td %s Tj ET" % (WIDTH - MARGIN - text_width(foot, "text", 8.5), literal(foot)))
        data = zlib.compress(b"\n".join(ops), 9)
        objects.append(b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %d %d] /Resources << /Font << /F1 3 0 R /F2 4 0 R /F3 5 0 R >> >> /Contents %d 0 R >>" % (WIDTH, HEIGHT, 8 + 2 * i))
        objects.append(b"<< /Length %d /Filter /FlateDecode >>\nstream\n%s\nendstream" % (len(data), data))
    out, offsets = b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n", []
    for i, o in enumerate(objects, 1):
        offsets.append(len(out))
        out += b"%d 0 obj\n%s\nendobj\n" % (i, o)
    xref = b"".join(b"%010d 00000 n \n" % o for o in offsets)
    return out + (b"xref\n0 %d\n0000000000 65535 f \n%strailer\n<< /Size %d /Root 1 0 R /Info 6 0 R >>\nstartxref\n%d\n%%%%EOF\n"
                  % (len(objects) + 1, xref, len(objects) + 1, len(out)))


def files(blocks):
    return {"HOW_TO_RUN.md": to_md(blocks), "HOW_TO_RUN.html": to_html(blocks), "HOW_TO_RUN.pdf": to_pdf(blocks)}
