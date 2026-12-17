
import json
import sys
from .core import demo, explain, grafico_svg

def _lang(args):
    if "--lang" in args:
        return {"pt": "pt", "es": "es"}.get(args[args.index("--lang") + 1], "en") \
            if args.index("--lang") + 1 < len(args) else "en"
    return "en"

def _mostrar(r, lang):
    print(f"term={r['term']} found={str(r['found']).lower()} clarity={r['score']}")
    print(r["headline"][lang])
    for item in r["items"]:
        print("-", item[lang])

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = _lang(args)
    cmd = args[0] if args else ""
    if cmd in ("--version", "version"):
        print("ara1166 1.0.0")
    elif cmd == "demo":
        _mostrar(demo(), lang)
    elif cmd == "guide":
        if len(args) < 2:
            print("usage: guide <file.json>", file=sys.stderr)
            return 2
        with open(args[1], encoding="utf-8") as f:
            dados = json.load(f)
        try:
            _mostrar(explain(dados.get("term", ""), dados.get("familiarity", 2)), lang)
        except ValueError as exc:
            print("error:", exc, file=sys.stderr)
            return 2
    elif cmd == "grafico":
        destino = args[1] if len(args) > 1 else "assets/grafico.svg"
        with open(destino, "w", encoding="utf-8", newline="\n") as f:
            f.write(grafico_svg())
        print("wrote", destino)
    elif cmd == "serve":
        from .server import serve
        serve()
    else:
        print("ARA 1166 Caregiver Guide\nusage: ara1166 demo|guide <file.json>|grafico [path]|serve|--version [--lang en|pt|es]")
    return 0
