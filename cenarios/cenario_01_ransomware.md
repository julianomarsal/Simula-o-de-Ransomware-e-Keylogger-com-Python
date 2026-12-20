# Cenário 01 — Simulação de ransomware

## Objetivo
Demonstrar o conceito de indisponibilidade de dados e recuperação, sem criptografar ou modificar arquivos originais.

## Procedimento
1. Execute `python ransomware/ransomware_simulado.py` na raiz.
2. Observe a pasta `ransomware/lab/`.
3. Confira que os arquivos `.txt` originais continuam legíveis.
4. Aceite a restauração digitando `s`.
5. Verifique que as cópias `.simulado` foram removidas e os originais preservados.

## Resultado esperado
O programa cria cópias codificadas com marcador didático e oferece restauração local. Isso representa apenas o fluxo conceitual; não é um ransomware real.

## Controles defensivos
Backups offline e testados, controle de acesso, atualização de sistemas, monitoramento de alterações em massa e princípio do menor privilégio.
