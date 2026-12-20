# Simulação de Ransomware e Keylogger com Python

Projeto educacional para demonstrar, em ambiente local e controlado, conceitos de ransomware e captura de entrada. Os exemplos são intencionalmente inofensivos: não criptografam arquivos originais, não capturam teclas do sistema e não executam ações ocultas.

## Requisitos
- Python 3.9 ou superior
- Nenhuma biblioteca externa

## Estrutura
- `ransomware/`: simulação reversível com cópias de arquivos fictícios.
- `keylogger/`: demonstração de registro apenas do texto digitado voluntariamente no próprio terminal.
- `cenarios/`: roteiro e análise dos cenários.
- `evidencias/`: instruções para registrar as execuções.
- `relatorio/`: conclusão e medidas defensivas.

## Execução
Na raiz do projeto:

```bash
python ransomware/ransomware_simulado.py
python keylogger/keylogger_simulado.py
```

O primeiro script cria arquivos de demonstração em `ransomware/lab/`, gera cópias com extensão `.simulado` e restaura essas cópias sem alterar os originais. O segundo recebe linhas digitadas pelo próprio participante; finalize com `/sair`.

## Segurança e limites
Não use arquivos pessoais ou dados reais. Não execute em diretórios externos ao projeto. Os scripts não têm persistência, comunicação de rede, execução automática, captura global de teclado ou exclusão de arquivos originais.

## Resultados
Consulte os roteiros em `cenarios/` e o relatório em `relatorio/conclusao.md`.
