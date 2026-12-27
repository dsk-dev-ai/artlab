"""artlab command-line interface."""

import argparse
import random
import sys

from artlab import __version__, core
from artlab.core import ART, list_pieces, show


def build_parser():
    p = argparse.ArgumentParser(
        prog="artlab",
        description="ASCII art in your terminal. Show bundled art, rainbow text, "
        "or animate it. Zero dependencies.",
    )
    p.add_argument(
        "piece",
        nargs="?",
        default=None,
        help="name of a piece to show (see 'artlab list')",
    )
    p.add_argument(
        "-t", "--text", default=None, help="render text as block letters (big ASCII)"
    )
    p.add_argument(
        "-l", "--list", action="store_true", help="list all available pieces"
    )
    p.add_argument("-r", "--random", action="store_true", help="show a random piece")
    p.add_argument(
        "-c",
        "--color",
        choices=["rainbow", "green", "cyan", "magenta", "none"],
        default="rainbow",
        help="color palette (default rainbow)",
    )
    p.add_argument(
        "-w", "--width", type=int, default=None, help="pad art to a fixed width"
    )
    p.add_argument("--no-center", action="store_true", help="don't center the art")
    p.add_argument("--no-color", action="store_true", help="don't colorize output")
    p.add_argument(
        "-a", "--animate", action="store_true", help="reveal the art with an animation"
    )
    p.add_argument("--version", action="version", version=f"artlab {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)

    if args.no_color:
        core.NO_COLOR = True

    if args.list:
        for name in list_pieces():
            print(f"  {name}")
        print(f"\n({len(ART)} pieces available)")
        return 0

    if args.text is not None:
        pieces = args.text if args.text else None
        show(
            text=args.text,
            color=args.color,
            width=args.width,
            center=not args.no_center,
            animate=args.animate,
        )
        return 0

    if args.random:
        key, art = random.choice(list(ART.items()))
        show(
            name=key,
            color=args.color,
            width=args.width,
            center=not args.no_center,
            animate=args.animate,
        )
        return 0

    if args.piece:
        from artlab.core import pick_piece

        if pick_piece(args.piece)[0] is None:
            print(
                f"artlab: unknown piece '{args.piece}' (try 'artlab -l')",
                file=sys.stderr,
            )
            return 1
        show(
            name=args.piece,
            color=args.color,
            width=args.width,
            center=not args.no_center,
            animate=args.animate,
        )
        return 0

    # default: random piece
    show(
        color=args.color,
        width=args.width,
        center=not args.no_center,
        animate=args.animate,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
