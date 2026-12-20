# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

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

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Avalia vulnerabilidades de segurança: probabilidade, impacto, severidade e correções | "Encontrei um possível SQL Injection num formulário de login." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   ├── app.py               Login de laboratório usado no teste de SQL Injection
│   └── knowledge/           O que o agente sabe sobre a DIO e sobre segurança
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    ├── youcom-mcp.md        Como conectar a busca do You.com
    └── prints/              Prints dos testes de segurança
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
