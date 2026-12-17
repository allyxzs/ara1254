"""CLI: demo | simulate FILE | grafico [PATH] | serve | --version"""
import json, sys
from .core import DEMO, simulate, grafico_svg

def main(argv=None):
    args = [x for x in (argv if argv is not None else sys.argv[1:])]
    lang = "en"
    if "--lang" in args:
        i = args.index("--lang"); lang = args[i + 1] if i + 1 < len(args) else "en"
        args = args[:i] + args[i + 2:]
    if lang not in ("en", "pt", "es"):
        print("invalid --lang (en|pt|es)", file=sys.stderr); return 2
    cmd = args[0] if args else "demo"
    try:
        if cmd == "--version": print("ara1254 1.0.0")
        elif cmd == "demo": print(json.dumps(simulate(DEMO), indent=2))
        elif cmd == "simulate":
            with open(args[1], encoding="utf-8") as f: data = json.load(f)
            print(json.dumps(simulate(data), indent=2))
        elif cmd == "grafico":
            path = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(path, "w", encoding="utf-8", newline="\n") as f: f.write(grafico_svg())
            print(path)
        elif cmd == "serve":
            from .web import serve; serve()
        else:
            print(__doc__, file=sys.stderr); return 2
    except Exception as e:
        print(f"error: {e}", file=sys.stderr); return 1
    return 0
