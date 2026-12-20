# Cenário 02 — Simulação de keylogger

## Objetivo
Mostrar como entradas podem ser registradas em um arquivo, usando somente texto fornecido voluntariamente pelo participante.

## Procedimento
1. Execute `python keylogger/keylogger_simulado.py`.
2. Digite duas ou três frases fictícias.
3. Digite `/sair` para encerrar.
4. Abra `keylogger/registro_demo.txt` e confira o conteúdo.

## Limites
O programa não usa hooks de teclado, não monitora outros aplicativos, não inicia com o sistema e não envia dados pela rede. Não digite senhas ou informações pessoais.

## Controles defensivos
Use autenticação multifator, mantenha o sistema atualizado, instale software somente de fontes confiáveis e monitore processos e acessos incomuns.
