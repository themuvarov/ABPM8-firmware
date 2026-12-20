"""Собирает docs/rotator-guide.md и docs/gen/wiki-page.md. Файлы схем и исходники не встраиваются: .drawio приложены к странице как вложения."""
import os

DOCS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tmpl = open(os.path.join(DOCS, "gen", "guide.tmpl.md"), encoding="utf-8").read()


def read(name):
    return open(os.path.join(DOCS, name), encoding="utf-8").read().rstrip() + "\n"


def puml(name):
    return "```plantuml\n" + read(name) + "```\n"


body = tmpl.replace("<!-- EMBED-PUML:rotator-assembly-v2.puml -->", puml("rotator-assembly-v2.puml"))

with open(os.path.join(DOCS, "rotator-guide.md"), "w", encoding="utf-8") as f:
    f.write(body)

with open(os.path.join(DOCS, "gen", "wiki-page.md"), "w", encoding="utf-8") as f:
    f.write(body.split("\n", 2)[2])  # без H1: заголовок задаёт страница
print("ok")
