# 🛡️ DIO Agent Cybersecurity

> Um agente de IA que analisa vulnerabilidades como um profissional de segurança: pergunta antes de agir, avalia o risco e ensina o raciocínio por trás da correção.

Projeto final do meu curso na [DIO](https://dio.me). Especializei um agente de IA como **mentor de cibersegurança** usando só arquivos em Markdown: uma skill, uma base de conhecimento e ajustes na persona. Nenhum modelo foi treinado.

O projeto foi construído a partir do [DIO Agent](https://github.com/digitalinnovationone/dio-agent), o agente de estudos open source da DIO.

---

## 🎯 A especialização e por quê

Dei ao agente a skill **`vulnerability-analysis`**. Com ela, o DIO Agent analisa uma vulnerabilidade como um profissional de segurança. Ele não sai respondendo direto. Primeiro, entende o contexto e confirma se o ambiente é seu e autorizado. Depois, separa fatos de suposições, mapeia o efeito na tríade CIA e avalia probabilidade, impacto e severidade. Por fim, orienta a correção e diferencia a contenção imediata da correção definitiva.

Escolhi essa especialização porque um chat genérico costuma pular direto para "é crítico, rode este comando". Um mentor precisa ensinar o raciocínio: por que a falha existe, por que a correção funciona e o que ainda fica de risco. Nenhum modelo foi treinado. O agente aprende só pelos arquivos em Markdown.

## 🗂️ Arquivos criados e alterados

| Arquivo | O que mudou |
|---------|-------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Criado.** Roteiro que o agente segue: contexto e autorização, tríade CIA, probabilidade, impacto, severidade, resposta e formato fixo de saída |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Criado.** Explica a skill para pessoas |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Criado.** Vulnerabilidade, ameaça e risco; tríade CIA; avaliação de risco; boas práticas |
| [`agent/persona.md`](agent/persona.md) | **Alterado.** Nova seção "Modo mentor de cibersegurança" |
| [`AGENTS.md`](AGENTS.md) | **Alterado.** Linha da skill na tabela de skills, o arquivo de conhecimento na base e a regra 10 de comportamento (modo mentor de cibersegurança) |
| [`agent/app.py`](agent/app.py) | **Criado.** Login de laboratório usado no teste de SQL Injection (já corrigido) |
| [`docs/prints/`](docs/prints/) | **Criado.** Evidências dos testes |

## 🚀 Como rodar no Hermes

1. Instale o Hermes seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Clone este repositório e abra um terminal **dentro da pasta do projeto** (a que tem o `AGENTS.md`). Aberto em outra pasta, o Hermes não encontra os arquivos.
3. Rode `hermes` e converse normalmente.

![Hermes rodando no terminal do VS Code](docs/prints/00-hermes-no-terminal-do-vscode.png)

## 🧪 Teste 1: SQL Injection no `app.py`

O `app.py` começou com um login vulnerável, que montava o SQL juntando o que a pessoa digitou:

```python
# Vulnerável: juntar o texto digitado na consulta permite SQL Injection
consulta = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
cursor.execute(consulta)
```

Pedi ao agente, como especialista em AppSec, que encontrasse a falha, explicasse a exploração, citasse a técnica do MITRE ATT&CK e reescrevesse o código, sem alterar o arquivo.

**1. O agente carrega a skill `vulnerability-analysis` e o `security-basics.md` antes de responder.**

![Skill e conhecimento carregados](docs/prints/01-sqli-skill-e-conhecimento-carregados.png)

**2. Separa o que é suspeito ou desconhecido e deixa claro que só testou num banco descartável, nunca em sistema de terceiros.**

![Suspeito ou desconhecido](docs/prints/02-sqli-suspeito-ou-desconhecido.png)

**3. Explica como a falha é explorada.** *(Este print é de uma rodada anterior do mesmo teste.)*

![Como a falha é explorada](docs/prints/03-sqli-como-a-falha-e-explorada.png)

**4. Avalia o impacto na tríade CIA, a probabilidade e o impacto, com a severidade como estimativa.**

![CIA, probabilidade e impacto](docs/prints/04-sqli-cia-probabilidade-impacto.png)

**5. Cita a técnica do MITRE ATT&CK e separa as mitigações imediatas da correção.**

![MITRE ATT&CK e mitigações](docs/prints/05-sqli-mitre-attack-e-mitigacoes.png)

> 🔎 **Conferi a resposta do agente:** a técnica correta é a **T1190 (Exploit Public-Facing Application)**. Mas a T1190 não tem sub-técnicas no MITRE ATT&CK, então a "T1190.001" citada pelo agente não existe. O agente acerta o raciocínio, mas toda citação de ID precisa ser conferida na fonte.

**6. Propõe a correção definitiva, cobrindo mais do que a consulta.**

![Correção definitiva](docs/prints/06-sqli-correcao-definitiva.png)

**7. Diz o que verificar a seguir e termina com uma pergunta de mentor, para eu explicar o raciocínio com as minhas palavras.**

![O que verificar e pergunta de mentor](docs/prints/06b-sqli-o-que-verificar-e-pergunta-de-mentor.png)

## 🧪 Teste 2: correção e nova varredura

Troquei pela consulta parametrizada:

```python
# Corrigido: consulta parametrizada; o driver trata os valores como dados, nunca como SQL
cursor.execute(
    "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?",
    (usuario, senha),
)
```

Na primeira varredura, o agente percebeu que a alteração **não tinha sido salva** no arquivo e não declarou "mitigado" só pela intenção. Depois de salvar, ele refez a varredura e testou 12 entradas maliciosas num banco descartável, e nenhuma passou. Ele também deixou claro o que o teste **não** prova, por exemplo que a senha ainda está em texto puro.

| | |
|---|---|
| ![Correção não salva](docs/prints/08-revarredura-correcao-nao-salva.png) | ![Agente pede decisão](docs/prints/09-revarredura-agente-pede-decisao.png) |
| ![SQLi mitigado](docs/prints/10-revarredura-sqli-mitigado.png) | ![Testes maliciosos](docs/prints/11-revarredura-testes-com-entradas-maliciosas.png) |
| ![O que o teste não prova](docs/prints/12-revarredura-o-que-o-teste-nao-prova.png) | ![Parametrizada vs hash](docs/prints/07-sqli-parametrizada-vs-hash-de-senha.png) |

## 🧪 Teste 3: servidor Ubuntu de laboratório exposto na internet

Descrevi o cenário sem dar detalhes. O agente aplicou a estrutura da skill e não converteu "porta aberta" em "crítico" automaticamente. Antes de sugerir qualquer coisa concreta, perguntou quais portas estão abertas, se o servidor tem dados reais e, principalmente, se a máquina era minha e se o teste era autorizado.

| | |
|---|---|
| ![Análise do Ubuntu](docs/prints/13-ubuntu-analise-pela-skill.png) | ![Perguntas de contexto](docs/prints/14-ubuntu-perguntas-de-contexto.png) |

## ✨ Melhoria escolhida: análise sempre no mesmo formato

A skill define um formato fixo de saída: o que é conhecido, o que é suspeito ou desconhecido, impacto na CIA, probabilidade, impacto, severidade, mitigação imediata, correção definitiva e o que verificar a seguir. Assim dá para comparar casos diferentes, como a SQL Injection e o servidor exposto, lado a lado.

> Todos os testes usaram apenas código e máquinas meus, em ambiente de laboratório.

---

## 📁 Estrutura do repositório

```
dio-agent-cybersecurity/
├── README.md                Este documento
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           Personalidade e tom, com o modo mentor de cibersegurança
│   ├── app.py               Login de laboratório usado no teste de SQL Injection
│   └── knowledge/           Base de conhecimento, incluindo security-basics.md
├── skills/
│   ├── vulnerability-analysis/   A skill criada neste projeto
│   └── ...                       Skills herdadas do DIO Agent
└── docs/
    └── prints/              Prints dos testes de segurança
```

---

## 👩‍💻 Autora

**Jessica Maia De Oliveira** · [GitHub](https://github.com/FarasJess)
