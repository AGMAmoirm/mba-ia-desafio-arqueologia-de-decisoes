"""Autoverificação das ADRs, do índice, do HLD e do README (desafio 04.11).

Uso, na raiz de um clone completo:  python3 docs/adrs/verificar_adrs.py [caminho/plantuml.jar]
Não depende de bibliotecas externas. Com o JAR do PlantUML (e Java), roda também o -checkonly do C4.
Verifica o working tree, para servir antes e depois do commit.
"""
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
BASE = "683762f"
STATUS = {"Proposed", "Accepted", "Rejected", "Deprecated", "Superseded"}
RELACOES = {"supersedes", "superseded by", "amends", "amended by", "depends on", "relates to"}
INVERSA = {"supersedes": "superseded by", "amends": "amended by"}
falhas = []


def git(*args, ok=False):
    r = subprocess.run(["git", "-C", str(RAIZ), *args], capture_output=True, text=True, encoding="utf8")
    return r.returncode == 0 if ok else r.stdout


def checa(cond, msg):
    print(("OK    " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


adrs = sorted((RAIZ / "docs/adrs").glob("ADR-*.md"))
checa(8 <= len(adrs) <= 16, f"{len(adrs)} ADRs (entre 8 e 16)")
checa([a.name[4:7] for a in adrs] == [f"{i:03}" for i in range(1, len(adrs) + 1)], "numeração contínua a partir de 001")
checa(all(re.fullmatch(r"ADR-\d{3}-[a-z0-9]+(-[a-z0-9]+)*\.md", a.name) for a in adrs), "nomes em ADR-NNN-kebab-case.md")

historico = set(git("log", "main", "--name-only", "--format=").split()) | set(git("ls-files").split())
meta, datas, todos_hashes, todos_caminhos = {}, [], set(), set()
for a in adrs:
    n = int(a.name[4:7])
    t = a.read_text("utf8")
    st = re.search(r"^- Status: (\w+)", t, re.M)
    dt = re.search(r"^- Data: (\d{4}-\d{2}-\d{2})$", t, re.M)
    checa(bool(st and st[1] in STATUS and dt), f"{a.name}: status do curso e data AAAA-MM-DD")
    datas.append(dt[1] if dt else "")
    secoes = ["## Contexto", "## Opções consideradas", "## Decisão", "## Consequências positivas", "## Consequências negativas"]
    checa(all(s in t for s in secoes), f"{a.name}: seções contexto, opções, decisão e consequências")
    hashes = set(re.findall(r"`([0-9a-f]{7,40})`", t))
    caminhos = {c for c in re.findall(r"`([A-Za-z0-9_.\-/]+\.[a-z]{2,4})`", t) if "/" in c or c in historico}
    checa(bool(hashes) and bool(caminhos), f"{a.name}: cita {len(hashes)} hash(es) e {len(caminhos)} caminho(s)")
    todos_hashes |= hashes
    todos_caminhos |= caminhos
    rel = re.findall(r"^- (supersedes|superseded by|amends|amended by|depends on|relates to): \[ADR-(\d{3})\]\((ADR-\d{3}-[^)]+)\)", t, re.M)
    for _, _, alvo in rel:
        checa((a.parent / alvo).is_file(), f"{a.name}: link de relação {alvo} existe")
    meta[n] = {"status": st[1] if st else "", "rel": {(r, int(m)) for r, m, _ in rel}, "titulo": t.splitlines()[0][2:].strip(), "data": dt[1] if dt else ""}
checa(datas == sorted(datas), "numeração segue a ordem das datas")

for extra in ["README.md", "docs/HLD.md", "docs/adrs/README.md"]:
    todos_hashes |= set(re.findall(r"`([0-9a-f]{7,40})`", (RAIZ / extra).read_text("utf8")))
ruins = [h for h in sorted(todos_hashes) if not git("cat-file", "-e", h + "^{commit}", ok=True)]
checa(not ruins, f"{len(todos_hashes)} hashes citados em ADRs, índice, HLD e README existem (git cat-file -e) {ruins}")
ausentes = [c for c in sorted(todos_caminhos) if c not in historico and not git("log", "main", "--oneline", "--", c).strip()]
checa(not ausentes, f"{len(todos_caminhos)} caminhos citados existem no HEAD ou na main {ausentes}")

# Relações: inversas e status
for n, m in meta.items():
    for r, alvo in m["rel"]:
        if r in INVERSA:
            checa((INVERSA[r], n) in meta.get(alvo, {}).get("rel", set()), f"ADR-{n:03} {r} ADR-{alvo:03} tem a inversa")
        if r == "supersedes":
            checa(meta[alvo]["status"] == "Superseded", f"ADR-{alvo:03} substituída tem status Superseded")

# Índice: tabela e Mermaid
indice = (RAIZ / "docs/adrs/README.md").read_text("utf8")
for n, m in meta.items():
    linha = next((l for l in indice.splitlines() if f"ADR-{n:03}-" in l and l.startswith("|")), "")
    checa(m["data"] in linha and m["status"] in linha and m["titulo"] in linha, f"índice lista ADR-{n:03} com número, título, status, data e link")
setas = {(int(a), r, int(b)) for a, r, b in re.findall(r'D(\d+)\["ADR-\d+"\] -->\|([a-z ]+)\| D(\d+)', indice)}
diretas = {(n, r, alvo) for n, m in meta.items() for r, alvo in m["rel"] if r not in INVERSA.values()}
checa(setas == diretas, f"Mermaid com {len(setas)} setas, igual aos metadados ({len(diretas)}) {setas ^ diretas}")
descartes = indice.split("## Candidatos avaliados que não viraram ADR")[-1]
n_desc = len([l for l in descartes.splitlines() if l.startswith("| ") and not l.startswith("| Candidato")])
checa(n_desc >= 4, f"{n_desc} candidatos descartados com justificativa (mínimo 4)")

# HLD linka as ADRs vigentes
hld = (RAIZ / "docs/HLD.md").read_text("utf8")
vigentes = [n for n, m in meta.items() if m["status"] == "Accepted"]
sem = [f"ADR-{n:03}" for n in vigentes if f"ADR-{n:03}-" not in hld]
checa(not sem, f"HLD linka as {len(vigentes)} ADRs Accepted {sem}")

# Links relativos
n_links, quebrados = 0, []
for doc in [RAIZ / "README.md", RAIZ / "docs/HLD.md", *sorted((RAIZ / "docs/adrs").glob("*.md"))]:
    for alvo in re.findall(r"\]\(([^)\s]+)\)", doc.read_text("utf8")):
        if alvo.startswith(("http://", "https://", "#")):
            continue
        n_links += 1
        if not (doc.parent / alvo.split("#")[0]).exists():
            quebrados.append(f"{doc.relative_to(RAIZ)} -> {alvo}")
checa(not quebrados, f"{n_links} links relativos resolvem {quebrados}")

# Restrições do enunciado (working tree contra a base)
checa(git("merge-base", "--is-ancestor", BASE, "HEAD", ok=True), f"{BASE} é ancestral do HEAD")
fora = git("diff", "--name-only", BASE, "--", ".", ":!docs/adrs", ":!docs/HLD.md", ":!docs/c4", ":!README.md").split()
fora += [f for f in git("ls-files", "--others", "--exclude-standard").split() if not f.startswith(("docs/adrs/", "docs/c4/")) and f not in ("docs/HLD.md", "README.md")]
checa(not fora, f"nada mudou fora das pastas permitidas {fora}")

# PlantUML
if len(sys.argv) > 1:
    r = subprocess.run(["java", "-jar", sys.argv[1], "-checkonly", str(RAIZ / "docs/c4/*.puml")], capture_output=True, text=True)
    checa(r.returncode == 0, f"PlantUML -checkonly docs/c4/*.puml termina com código {r.returncode}")

print(f"\n{len(falhas)} falha(s)")
sys.exit(1 if falhas else 0)
