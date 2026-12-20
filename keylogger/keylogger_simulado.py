"""Demonstração de logging consentido: lê somente texto digitado neste terminal."""
from datetime import datetime
from pathlib import Path

OUTPUT = Path(__file__).resolve().parent / "registro_demo.txt"


def main():
    print("=== Simulador didático de entrada ===")
    print("Digite mensagens fictícias. Nada é capturado fora deste terminal.")
    print("Use /sair para encerrar. Não digite senhas ou dados pessoais.")
    linhas = []
    while True:
        entrada = input("> ")
        if entrada.strip().lower() == "/sair":
            break
        linhas.append(f"{datetime.now().isoformat(timespec='seconds')} | {entrada}")
    OUTPUT.write_text("\n".join(linhas) + ("\n" if linhas else ""), encoding="utf-8")
    print(f"{len(linhas)} linha(s) de demonstração gravadas em: {OUTPUT}")


if __name__ == "__main__":
    main()
