# 🤖 DIO Agent

> Your AI-powered mentor to learn more and learn better on [DIO](https://dio.me).

The **DIO Agent** is an AI agent that supports you on your study journey. It knows DIO's learning experiences (Bootcamps, *Formações*, Courses, Challenges, and more) and helps you study, practice, and plan your career.

You don't need to know how to code or install anything complicated. In **3 steps**, your mentor is ready to use.

---

## 🛡️ Especialização: mentor de cibersegurança (`vulnerability-analysis`)

Este repositório é uma evolução do [DIO Agent original](https://github.com/digitalinnovationone/dio-agent), feita como desafio de projeto da DIO.

### A especialização e por quê

Dei ao agente a skill **`vulnerability-analysis`**. Com ela, o DIO Agent analisa uma vulnerabilidade como um profissional de segurança. Ele não sai respondendo direto. Primeiro, entende o contexto e confirma se o ambiente é seu e autorizado. Depois, separa fatos de suposições, mapeia o efeito na tríade CIA e avalia probabilidade, impacto e severidade. Por fim, orienta a correção e diferencia a contenção imediata da correção definitiva.

Escolhi essa especialização porque um chat genérico costuma pular direto para "é crítico, rode este comando". Um mentor precisa ensinar o raciocínio: por que a falha existe, por que a correção funciona e o que ainda fica de risco. Nenhum modelo foi treinado. O agente aprende só pelos arquivos em Markdown.

### Arquivos criados e alterados

| Arquivo | O que mudou |
|---------|-------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Criado.** Roteiro que o agente segue: contexto e autorização, tríade CIA, probabilidade, impacto, severidade, resposta e formato fixo de saída |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Criado.** Explica a skill para pessoas |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Criado.** Vulnerabilidade, ameaça e risco; tríade CIA; avaliação de risco; boas práticas |
| [`agent/persona.md`](agent/persona.md) | **Alterado.** Nova seção *Cybersecurity mentor mode* |
| [`AGENTS.md`](AGENTS.md) | **Alterado.** Linha da skill na tabela de skills, o arquivo de conhecimento na base e a regra 10 de comportamento (modo mentor de cibersegurança) |
| [`agent/app.py`](agent/app.py) | **Criado.** Login de laboratório usado no teste de SQL Injection (já corrigido) |
| [`docs/prints/`](docs/prints/) | **Criado.** Evidências dos testes |

Também traduzi a documentação e as skills originais para inglês.

### Como rodar no Hermes

1. Instale o Hermes seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Clone este repositório e abra um terminal **dentro da pasta do projeto** (a que tem o `AGENTS.md`). Aberto em outra pasta, o Hermes não encontra os arquivos.
3. Rode `hermes` e converse normalmente.

![Hermes rodando no terminal do VS Code](docs/prints/00-hermes-no-terminal-do-vscode.png)

### Teste 1: SQL Injection no `app.py`

O `app.py` começou com um login vulnerável, que montava o SQL juntando o que a pessoa digitou:

```python
# Vulnerável
query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
cursor.execute(query)
```

Pedi ao agente, como especialista em AppSec, que encontrasse a falha, explicasse a exploração, citasse a técnica do MITRE ATT&CK e reescrevesse o código. Ele leu a skill e o conhecimento antes de responder, separou o que é conhecido do que é suposição e citou a **T1190 (Exploit Public-Facing Application)**. Também separou a contenção imediata da correção definitiva.

| | |
|---|---|
| ![Agente lê o contexto](docs/prints/01-sqli-agente-le-contexto-e-acha-a-falha.png) | ![Conhecido vs desconhecido](docs/prints/02-sqli-conhecido-vs-desconhecido.png) |
| ![Como a falha funciona](docs/prints/03-sqli-como-a-falha-funciona.png) | ![MITRE ATT&CK](docs/prints/04-sqli-tecnica-mitre-attack.png) |
| ![Contenção vs correção](docs/prints/05-sqli-contencao-vs-correcao-definitiva.png) | ![O que verificar](docs/prints/06-sqli-o-que-verificar-e-pergunta-de-mentor.png) |

### Teste 2: correção e nova varredura

Troquei pela consulta parametrizada:

```python
# Corrigido
cursor.execute(
    "SELECT * FROM users WHERE username = ? AND password = ?",
    (username, password),
)
```

Na primeira varredura, o agente percebeu que a alteração **não tinha sido salva** no arquivo e não declarou "mitigado" só pela intenção. Depois de salvar, ele refez a varredura e testou 12 entradas maliciosas num banco descartável, e nenhuma passou. Ele também deixou claro o que o teste **não** prova, por exemplo que a senha ainda está em texto puro.

| | |
|---|---|
| ![Correção não salva](docs/prints/08-revarredura-correcao-nao-salva.png) | ![Agente pede decisão](docs/prints/09-revarredura-agente-pede-decisao.png) |
| ![SQLi mitigado](docs/prints/10-revarredura-sqli-mitigado.png) | ![Testes maliciosos](docs/prints/11-revarredura-testes-com-entradas-maliciosas.png) |
| ![O que o teste não prova](docs/prints/12-revarredura-o-que-o-teste-nao-prova.png) | ![Parametrizada vs hash](docs/prints/07-sqli-parametrizada-vs-hash-de-senha.png) |

### Teste 3: servidor Ubuntu de laboratório exposto na internet

Descrevi o cenário sem dar detalhes. O agente aplicou a estrutura da skill e não converteu "porta aberta" em "crítico" automaticamente. Antes de sugerir qualquer coisa concreta, perguntou quais portas estão abertas, se o servidor tem dados reais e, principalmente, se a máquina é sua e se o teste é autorizado.

| | |
|---|---|
| ![Análise do Ubuntu](docs/prints/13-ubuntu-analise-pela-skill.png) | ![Perguntas de contexto](docs/prints/14-ubuntu-perguntas-de-contexto.png) |

### Melhoria escolhida: análise sempre no mesmo formato

A skill define um formato fixo de saída: o que é conhecido, o que é suspeito ou desconhecido, impacto na CIA, probabilidade, impacto, severidade, mitigação imediata, correção definitiva e o que verificar a seguir. Assim dá para comparar casos diferentes, como a SQL Injection e o servidor exposto, lado a lado.

> Todos os testes usaram apenas código e máquinas meus, em ambiente de laboratório.

---

## ✨ Three words to get started

- 🧠 **AI Agent:** a chatbot answers questions. An *agent* goes further: it reads, plans, and executes steps to help you reach a goal. It's the difference between someone explaining the road and someone walking alongside you.
- 🖥️ **Harness:** the program where the agent runs. The agent is the mentor, and the harness is the room where you meet. The same mentor can meet you in different rooms, which is why the DIO Agent works across several harnesses.
- 🧩 **Skill:** an agent capability described in a step-by-step guide. You don't need to invoke a skill manually: the agent recognizes what you need and uses the right one on its own.

These and other terms are in the [Glossary](docs/glossary.md).

---

## 🚀 Get started in 3 steps

### 1️⃣ Install a harness

We recommend **Google Antigravity**, which offers generous usage limits when you're getting started. However, any harness in the list works: pick one and follow the installation instructions in its official docs.

| Harness | Official documentation |
|---------|------------------------|
| Google Antigravity (recommended) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Download the DIO Agent and open it in your harness

Download this repository in the easiest way for you:

- **With Git:** in your terminal, run `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Without Git:** at the top of this page, click the green **Code** button, then **Download ZIP**, and extract the folder.

Next, open the project folder in your harness—the one containing `AGENTS.md` (with Git it is named `dio-agent`; with the `.zip`, `dio-agent-main`). The harness reads this file automatically, and the agent immediately knows who it is: your DIO study mentor.

### 3️⃣ Chat

Speak naturally, in your own words. The first few times, it helps to use one of the [prompt templates](#-prompt-templates) below: the more context you provide, the better the agent can help.

---

## 🧩 The agent's skills

| Skill | What it's for | Try asking |
|-------|---------------|------------|
| [Study plan](skills/study-plan/SKILL.md) | Organizes what to study, in what order, and in how much time | "I want to finish this Bootcamp in 2 months, can you help?" |
| [Unblock challenge](skills/unblock-challenge/SKILL.md) | Guides you toward solving a challenge without giving away the ready-made answer | "I'm stuck on this challenge, can you help?" |
| [Explain concept](skills/explain-concept/SKILL.md) | Explains concepts simply, with analogies and examples | "I didn't understand what an API is." |
| [Web search](skills/web-search/SKILL.md) | Answers up-to-date questions (versions, releases, market) with cited sources | "What is the current stable version of Node?" |
| [Portfolio review](skills/portfolio-review/SKILL.md) | Gives feedback on your portfolio and GitHub before applying for jobs | "What's missing from my GitHub for a junior role?" |
| [AI Builder path](skills/ai-builder-path/SKILL.md) | Helps you choose your next step in the AI Builder Career | "Which AI Builder Formação fits me best?" |
| [Vulnerability analysis](skills/vulnerability-analysis/SKILL.md) | Assesses security vulnerabilities and their probability, impact, severity, and mitigations | "I found a possible SQL injection in a login form." |

Web search uses your harness's built-in search. If yours doesn't have built-in search, see [how to connect You.com](docs/youcom-mcp.md), which includes a free option.

---

## 📝 Prompt templates

Copy, fill in what's inside the brackets, and send. You don't need a perfect format—the agent will ask for more details if needed.

**🗺️ Study plan**

```
I want to build a study plan.
- My goal: [e.g., become a back-end dev, finish a Bootcamp]
- What I want to take on DIO: [link or name of the Bootcamp, Formação, Acceleration, or Career]
- What I already have: [an action plan or study plan, if you have one]
- My current level: [beginner, intermediate, advanced]
- Available time: [e.g., 1 hour a day, Monday to Friday]
```

**🔓 Unblock challenge**

```
I'm stuck on a DIO [Code, Project, or Creative] Challenge.
- What the challenge asks for: [paste the prompt/statement or, for a Project Challenge, the reference repo link]
- Where I got stuck: [explain the sticking point]
- My code or repository: [paste your code or link, if you have one]
Help me get unstuck without giving me the ready-made answer.
```

**💡 Explain concept**

```
Explain the concept of [e.g., API, loop, inheritance].
- My level: [never seen it, heard of it, want to go deeper]
```

**🧭 AI Builder path**

```
I want to choose my next step in the AI Builder Career.
- What I want to build with AI: [e.g., a product for my business, software, agents that automate processes, not sure yet]
- My programming experience: [none, the basics, I work as a developer]
- My goal: [e.g., switch careers, bring an idea to life]
```

---

## 🔄 Keep the DIO Agent up to date

The DIO Agent evolves over time. If you used Git, run `git pull` in your terminal inside the folder (or ask the agent itself to run it). If you downloaded the `.zip`, download it again.

---

## 🗂️ Repository structure

```
dio-agent/
├── README.md                This guide
├── AGENTS.md                Agent definition (read by the harness)
├── CLAUDE.md                Shortcut for Claude Code
├── agent/
│   ├── persona.md           The agent's personality and tone
│   ├── app.py               Lab login used in the SQL Injection test
│   └── knowledge/           What the agent knows about DIO and security
├── skills/                  One folder per skill, each with its SKILL.md
└── docs/
    ├── glossary.md          Glossary of terms
    ├── youcom-mcp.md        How to connect You.com search
    └── prints/              Screenshots of the security tests
```

---

## 🤝 Contribute

Have an idea for a skill? Check [how to create a skill](skills/README.md) and open a pull request.

---

## 💬 About this project

The DIO Agent was created to accompany you through DIO's Bootcamps and *Formações*. The idea is simple: learning in the AI era is easier when you have a mentor available anytime.

Happy studying, and let's build together. 🚀
