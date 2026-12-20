"""Demonstração segura: cria cópias .simulado e restaura sem tocar nos originais."""
from pathlib import Path
import base64

ROOT = Path(__file__).resolve().parent
LAB = ROOT / "lab"
MARKER = b"SIMULACAO-EDUCACIONAL:"


def preparar_arquivos():
    LAB.mkdir(exist_ok=True)
    exemplos = {
        "anotacoes.txt": "Arquivo fictício para o laboratório.\n",
        "relatorio.txt": "Este conteúdo será preservado durante a simulação.\n",
    }
    for nome, conteudo in exemplos.items():
        destino = LAB / nome
        if not destino.exists():
            destino.write_text(conteudo, encoding="utf-8")


def simular():
    preparar_arquivos()
    for original in LAB.glob("*.txt"):
        conteudo = original.read_bytes()
        codificado = MARKER + base64.b64encode(conteudo)
        (LAB / (original.name + ".simulado")).write_bytes(codificado)
        print(f"[SIMULAÇÃO] Cópia demonstrativa criada: {original.name}.simulado")
    print("Arquivos originais foram mantidos intactos.")


def restaurar():
    for copia in LAB.glob("*.txt.simulado"):
        dados = copia.read_bytes()
        if not dados.startswith(MARKER):
            print(f"[IGNORADO] Formato não reconhecido: {copia.name}")
            continue
        conteudo = base64.b64decode(dados[len(MARKER):])
        original = LAB / copia.name.removesuffix(".simulado")
        original.write_bytes(conteudo)
        copia.unlink()
        print(f"[RESTAURADO] {original.name}")


if __name__ == "__main__":
    print("=== Ransomware simulado (somente arquivos fictícios) ===")
    simular()
    resposta = input("Restaurar as cópias de demonstração agora? [s/N] ").strip().lower()
    if resposta == "s":
        restaurar()
    else:
        print(f"Cópias mantidas somente na pasta de laboratório: {LAB}")
