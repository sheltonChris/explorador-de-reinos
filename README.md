# Explorador de Reinos — Yggdrasil

Bem-vindo ao explorador de reinos! Aqui você poderá explorar os nove mundos 
e todos os mistérios que a mitologia nórdica guarda.

Você pode tanto explorar com nossos personagens pré-configurados, 
ou criar seu próprio personagem na Forja de Heróis.

---

## Como rodar

Clone o repositório e execute os módulos:

git clone (https://github.com/sheltonChris/explorador-de-reinos.git)
cd explorador-de-reinos
python yggdrasil.py   # Explorador dos nove reinos
python storage.py     # Forja de personagens (criar ou ver heróis)

Requer apenas Python 3. Nenhuma biblioteca externa.

---

## O que você encontra aqui

- **Nove mundos** para explorar: Asgard, Midgard, Jotunheim, Niflheim...
- **Oráculo das Runas**: responda enigmas e desbloqueie novos reinos.
- **Forja de Heróis**: crie personagens com distribuição de pontos.
- **Persistência**: heróis são salvos em JSON automaticamente.

---

## Comandos do jogo

No explorador:
- viajar : escolher um reino vizinho para visitar
- localização : mostrar o reino atual
- oraculo : consultar o oráculo para ganhar runas
- sair : encerrar a jornada

Na forja:
- 1 : criar novo herói
- 2 : ver heróis salvos
- 3 : sair

---

## Estrutura do projeto

yggdrasil.py      → jogo principal (explorador)
kingdoms.py       → dados dos reinos e descrições
oracule.py        → oráculo com perguntas e runas
create_person.py  → função de criação de personagem
storage.py        → menu da forja e persistência JSON
herois.json       → arquivo de heróis (gerado ao executar)

---

## Melhorias planejadas
- Impedir criação de heróis com nomes duplicados.
- Limitar o número máximo de heróis na Forja.
- Adicionar opção de deletar heróis.
- Integrar personagens criados ao explorador de reinos.

---

## Créditos

Criado como projeto de férias para aprender Python, 
inspirado pela mitologia nórdica e pelo desejo de explorar mundos.
