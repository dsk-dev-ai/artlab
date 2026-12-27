"""artlab - ASCII art in your terminal.

Bundled ASCII art library, a zero-dependency block-letter text renderer,
color/rainbow helpers, and simple frame animation. Zero dependencies.
"""

import colorsys
import random
import shutil
import sys
import time

# --------------------------------------------------------------------------
# Bundled ASCII art library
# --------------------------------------------------------------------------

ART = {
    "robot": r"""        .-"""
    + """"""
    + r""".
      .'_________'.
     /   _    _    \
    |  (o)  (o)   |
    |     ___     |
    |  \_______/  |
     \   _   _   /
      |  [ o ]  |
      |___|_|___|
     /  |  |  |  \
    |   |  |  |   |
    ~~~~~~~~~~~~~""",
    "cat": r"""   /\_/\
  ( o.o )
   > ^ <
  /     \
  \_____/  meow""",
    "dog": r"""   / \__
  (    @\___
  /         O
 /   (_____/
/_____/   U
   dog""",
    "fox": r""" /\_/\
( o.o )
 > ^ <
/  _  \
\__|__/  ring-ding-ding""",
    "dragon": r"""   __====-_  _-====___
 _--^^^#####//      \\#####^^^--_
-^##########/ (    ) \##########^-
############/  (  )  \############
###########/    (   )  \###########
#########/ (    )  (    ) \#########
########(      ( )  ( )      )#######
#########\      (   )      /#########
  #######\    (     )    /#######
   ####### \  (     )  /#######
    #######  \______/  #######
     d r a g o n""",
    "unicorn": r"""          /
      \  /
   \  /____
    (   ____\_________
  ___/   \____\tttt___
 /   \____(  ' '  )  |\
(    o'  (o o)  )   | )
 \   \    (_,_)\___/  /
  \   \____)___(____  )
   \__(___________\__/
    unicorn ~*~*~""",
    "heart": r"""  ******       ******
 *********   *********
*********** ***********
 *********************
  *******************
   *****************
    ***************
     *************
      ***********
       *********
        *******
         *****
          ***
           *""",
    "yoda": r"""     ..,
    ( o o )
   (  >  <  )
   /A     A\
   |+. _ .+|
    \_|_|_/
     v   v
    use the source""",
    "octopus": r"""       _
    .-(   )-.
   /  _   _  \
  ( (o)(o)(o) )
   \  \___/  /
    \_______/
     |     |
    /|     |\
   / |_____| \
   ~~~     ~~~
   octopus""",
    "ghost": r"""    .-~~~~-.
   /  ____  \
  |  /    \  |
  | |  o  o | |
  |  \____/  |
   \  ____  /
    | |  | |
     \|__|/
     / /  \ \
    ~~    ~~
    boo!""",
}

# --------------------------------------------------------------------------
# Minimal block-letter text renderer (zero-dependency figlet-style)
# --------------------------------------------------------------------------

_FONT = {}

_Q = [" ##### ", "##   ##", "##   ##", "##   ##", " ##### "]
_W = ["##   ##", "##   ##", "## ## ##", "#### ###", "##   ##"]
_H = ["##   ##", "##   ##", "#######", "##   ##", "##   ##"]
_A = [" ##### ", "##   ##", "#######", "##   ##", "##   ##"]
_R = [" ##### ", "##   ##", "#####  ", "##  ## ", "##   ##"]
_T = ["#######", "   #   ", "   #   ", "   #   ", "   #   "]
_P = ["###### ", "##   ##", "###### ", "##     ", "##     "]
_L = ["##     ", "##     ", "##     ", "##     ", "#######"]
_I = ["###", " # ", " # ", " # ", "###"]
_E = ["#######", "##     ", "#####  ", "##     ", "#######"]
_S = [" ######", "##     ", " ##### ", "     ##", "###### "]
_O = [" ##### ", "##   ##", "##   ##", "##   ##", " ##### "]
_U = ["##   ##", "##   ##", "##   ##", "##   ##", " ##### "]
_N = ["##    #", "###   #", "## #  #", "##  # #", "##   ##"]
_Y = ["##   ##", "##   ##", " ##### ", "   ##  ", "   ##  "]
_G = [" ##### ", "##     ", "##  ###", "##   ##", " ##### "]
_D = ["###### ", "##   ##", "##   ##", "##   ##", "###### "]
_K = ["##  ## ", "## ##  ", "####   ", "## ##  ", "##  ## "]
_X = ["##   ##", " ## ## ", "  ###  ", " ## ## ", "##   ##"]
_Z = ["#######", "    ## ", "   ##  ", "  ##   ", "#######"]
_V = ["##   ##", "##   ##", "##   ##", " ## ## ", "  ###  "]
_J = ["    ###", "     ##", "     ##", "##   ##", " ##### "]
_M = ["##  ##  ##", "### ### ##", "## # # ##", "##     ##", "##     ##"]
_B = ["###### ", "##   ##", "###### ", "##   ##", "###### "]
_F = ["#######", "##     ", "#####  ", "##     ", "##     "]
_C = [" ##### ", "##     ", "##     ", "##     ", " ##### "]

_FONT = {
    "0": _O,
    "1": ["  ##  ", " ####  ", "   ##  ", "   ##  ", "  ## "],
    "2": [" #### ", "     ##", " #### ", "##    ", "##### "],
    "3": [" #### ", "     ##", " #### ", "     ##", " #### "],
    "4": ["##  ##", "##  ##", "#######", "    ##", "    ##"],
    "5": ["#######", "##     ", "#####  ", "     ##", "##### "],
    "6": [" ##### ", "##     ", "###### ", "##   ##", " ##### "],
    "7": ["#######", "    ## ", "   ##  ", "  ##   ", "  ##   "],
    "8": [" ##### ", "##   ##", " ##### ", "##   ##", " ##### "],
    "9": [" ##### ", "##   ##", " #######", "     ##", " ##### "],
    ".": ["    ", "    ", "    ", "    ", " ## "],
    " ": ["  ", "  ", "  ", "  ", "  "],
    "!": ["###", "###", "###", "   ", " # "],
    "?": ["#### ", "    ##", "  ## ", "      ", "  #  "],
    "-": ["     ", "     ", "#####", "     ", "     "],
}

# Assign letters to their glyphs
for _char, _glyph in [
    ("A", _A),
    ("B", _B),
    ("C", _C),
    ("D", _D),
    ("E", _E),
    ("F", _F),
    ("G", _G),
    ("H", _H),
    ("I", _I),
    ("J", _J),
    ("K", _K),
    ("L", _L),
    ("M", _M),
    ("N", _N),
    ("O", _O),
    ("P", _P),
    ("Q", _Q),
    ("R", _R),
    ("S", _S),
    ("T", _T),
    ("U", _U),
    ("V", _V),
    ("W", _W),
    ("X", _X),
    ("Y", _Y),
    ("Z", _Z),
]:
    _FONT[_char] = _glyph


def render_text(text, font="block"):
    """Render text as block letters (zero dependencies). Returns list of lines."""
    lines = ["" for _ in range(5)]
    for ch in text.upper():
        glyph = _FONT.get(ch, _FONT[" "])
        for i in range(5):
            lines[i] += glyph[i] + " "
    return [line.rstrip() for line in lines]


# --------------------------------------------------------------------------
# Color helpers
# --------------------------------------------------------------------------

NO_COLOR = False
FORCE_COLOR = False

RESET = "\033[0m"


def _should_colorize(palette, out):
    if NO_COLOR or palette[0] == "":
        return False
    if FORCE_COLOR:
        return True
    return bool(getattr(out, "isatty", lambda: False)())


def _rainbow_codes(n):
    codes = []
    for i in range(n):
        h = i / max(1, n) if n > 1 else 0.0
        r, g, b = colorsys.hsv_to_rgb(h, 1.0, 1.0)
        codes.append(f"\033[38;2;{int(r * 255)};{int(g * 255)};{int(b * 255)}m")
    return codes


def _color_lines(lines, palette, cycle=False, out=None):
    if not _should_colorize(palette, out):
        return lines
    res = []
    for idx, line in enumerate(lines):
        code = palette[idx % len(palette)] if cycle else palette[0]
        res.append(code + line + RESET)
    return res


RAINBOW_PALETTE = [
    "\033[38;5;196m",
    "\033[38;5;208m",
    "\033[38;5;226m",
    "\033[38;5;46m",
    "\033[38;5;39m",
    "\033[38;5;93m",
    "\033[38;5;201m",
]
GREEN = "\033[38;5;82m"
CYAN = "\033[38;5;45m"
MAGENTA = "\033[38;5;201m"


def _palette(kind):
    return {
        "rainbow": RAINBOW_PALETTE,
        "green": [GREEN],
        "cyan": [CYAN],
        "magenta": [MAGENTA],
        "none": [""],
    }.get(kind, RAINBOW_PALETTE)


# --------------------------------------------------------------------------
# Art selection and display
# --------------------------------------------------------------------------


def list_pieces():
    return sorted(ART.keys())


def pick_piece(name=None):
    if name:
        name = name.lower()
        if name in ART:
            return name, ART[name]
        for key in ART:
            if key.startswith(name):
                return key, ART[key]
        return None, None
    return None, None


def show(
    name=None,
    text=None,
    color="rainbow",
    width=None,
    center=True,
    animate=False,
    frames=20,
    delay=0.06,
    out=None,
    return_lines=False,
):
    """Render and (optionally) print art. Returns the rendered lines."""
    if out is None:
        out = sys.stdout

    def build():
        if text is not None:
            return render_text(text)
        if name:
            key, art = pick_piece(name)
            if not art:
                return None
            return art.splitlines()
        key, art = random.choice(list(ART.items()))
        return art.splitlines()

    lines = build()
    if lines is None:
        return None
    if return_lines:
        return lines

    lines = _fit_width(lines, width, center=center)
    lines = _color_lines(lines, _palette(color), cycle=(color == "rainbow"), out=out)
    if animate:
        _animate(lines, out, frames, delay)
    else:
        for line in lines:
            out.write(line + "\n")
        out.flush()
    return lines


def _fit_width(lines, width, center=True):
    if not width:
        maxlen = max((len(line) for line in lines), default=0)
        width = maxlen
    return [_center(line, width) if center else line for line in lines]


def _center(line, width):
    pad = width - len(line)
    if pad <= 0:
        return line
    left = pad // 2
    return " " * left + line


def _animate(lines, out, frames, delay):
    terminal = shutil.get_terminal_size((80, 24)).lines
    height = len(lines)
    for frame in range(frames):
        upto = int((frame + 1) / frames * height)
        view = lines[max(0, upto - min(terminal, height)) : upto]
        out.write("\033[H\033[J")
        for line in view:
            out.write(line + "\n")
        out.flush()
        time.sleep(delay)


def random_piece():
    name, art = random.choice(list(ART.items()))
    return name, art


def pieces_count():
    return len(ART)


def main_extras():
    return None
