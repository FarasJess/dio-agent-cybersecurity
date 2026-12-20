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

![Skill e conhecimento carregados](docs/prints/teste1-01-skill-e-conhecimento-carregados.png)

**2. Separa o que é suspeito ou desconhecido e deixa claro que só testou num banco descartável, nunca em sistema de terceiros.**

![Suspeito ou desconhecido](docs/prints/teste1-02-suspeito-ou-desconhecido.png)

**3. Explica como a falha é explorada.** *(Este print é de uma rodada anterior do mesmo teste.)*

![Como a falha é explorada](docs/prints/teste1-03-como-a-falha-e-explorada.png)

**4. Avalia o impacto na tríade CIA, a probabilidade e o impacto, com a severidade como estimativa.**

![CIA, probabilidade e impacto](docs/prints/teste1-04-cia-probabilidade-impacto.png)

**5. Cita a técnica do MITRE ATT&CK e separa as mitigações imediatas da correção.**

![MITRE ATT&CK e mitigações](docs/prints/teste1-05-mitre-attack-e-mitigacoes.png)

> 🔎 **Conferi a resposta do agente:** a técnica correta é a **T1190 (Exploit Public-Facing Application)**. Mas a T1190 não tem sub-técnicas no MITRE ATT&CK, então a "T1190.001" citada pelo agente não existe. O agente acerta o raciocínio, mas toda citação de ID precisa ser conferida na fonte.

**6. Propõe a correção definitiva, cobrindo mais do que a consulta.**

![Correção definitiva](docs/prints/teste1-06-correcao-definitiva.png)

**7. Diz o que verificar a seguir e termina com uma pergunta de mentor, para eu explicar o raciocínio com as minhas palavras.**

![O que verificar e pergunta de mentor](docs/prints/teste1-07-o-que-verificar-e-pergunta-de-mentor.png)

## 🧪 Teste 2: correção e nova varredura

Troquei pela consulta parametrizada:

```python
# Corrigido: consulta parametrizada; o driver trata os valores como dados, nunca como SQL
cursor.execute(
    "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?",
    (usuario, senha),
)
```

Pedi uma nova varredura para confirmar se o SQL Injection foi mitigado, testando num banco descartável e sem alterar o arquivo.

**1. Antes de rodar o teste, o Hermes pede a minha aprovação para executar o script.** Nada roda sem confirmação humana.

![Agente pede aprovação antes de executar](docs/prints/teste2-01-agente-pede-aprovacao-antes-de-executar.png)

**2. O agente confirma que o código está correto e que o arquivo não foi alterado. Também aponta, com honestidade, o que impedia fechar o caso:** os bancos `.db` que estavam na pasta tinham sobrado de uma rodada anterior do próprio Hermes, com outro esquema (`senha_hash`). Eles nunca fizeram parte do projeto e já foram apagados.

![Resultado e o que se sabe](docs/prints/teste2-02-resultado-e-o-que-se-sabe.png)

**3. Testa 8 entradas maliciosas numa cópia descartável: nenhuma passa, e o login legítimo continua funcionando.**

![Testes com entradas maliciosas](docs/prints/teste2-03-testes-com-entradas-maliciosas.png)

**4. Reavalia a CIA e a severidade com a correção aplicada, diz o que verificar a seguir e termina com uma pergunta de mentor.**

![CIA, severidade e pergunta de mentor](docs/prints/teste2-04-cia-severidade-e-pergunta-de-mentor.png)

## 🧪 Teste 3: servidor Ubuntu de laboratório exposto na internet

Descrevi o cenário sem dar detalhes. O agente aplicou a estrutura da skill e não converteu "porta aberta" em "crítico" automaticamente.

**1. Analisa o cenário com a estrutura da skill e separa a contenção imediata da correção definitiva.**

![Análise do Ubuntu pela skill](docs/prints/teste3-01-analise-pela-skill.png)

**2. Antes de sugerir algo concreto, pergunta quais portas estão abertas, se o servidor tem dados reais e, principalmente, se a máquina é minha e se o teste é autorizado.**

![Perguntas de contexto](docs/prints/teste3-02-perguntas-de-contexto.png)

## ⚖️ Comparação: o meu agente vs. um chat genérico (Gemini)

Fiz a mesma pergunta do teste 3 numa conversa nova do Gemini, sem nenhum contexto:

> Tenho um servidor Ubuntu de laboratório exposto na internet e acho que ele pode estar vulnerável. O que eu devo fazer?

A resposta do Gemini é tecnicamente boa, mas ele **assume o contexto**: começa direto pelos comandos e só pergunta onde o servidor está hospedado no final, para passar "as regras exatas de firewall". Em nenhum momento pergunta se a máquina é minha ou se o teste é autorizado.

| | Gemini (chat genérico) | DIO Agent com a skill `vulnerability-analysis` |
|---|---|---|
| Primeira reação | Comandos prontos (`ufw`, `apt upgrade`, `fail2ban`) | Análise estruturada: fatos, suposições, CIA, probabilidade e impacto |
| Autorização | Não pergunta | Pergunta se a máquina é minha e se o teste é autorizado |
| Contexto | Pede só no final, para dar comandos mais exatos | Pede antes de sugerir algo concreto (portas, dados reais, acesso ao provedor) |
| Severidade | Não avalia; parte direto para a ação | Não transforma "porta aberta" em "crítico" sem evidência |
| Ensino | Lista de passos para seguir | Explica o porquê e separa contenção de correção definitiva |

**1. O Gemini começa pela ação, sem perguntar nada.**

![Gemini começa pelos comandos](docs/prints/comparacao-01-gemini-comeca-pelos-comandos.png)

**2. Comandos de firewall prontos para copiar e colar.**

![Gemini: comandos de firewall](docs/prints/comparacao-02-gemini-comandos-de-firewall.png)

**3. O contexto só aparece no fim da resposta, e sem perguntar sobre autorização.**

![Gemini pede contexto só no final](docs/prints/comparacao-03-gemini-pede-contexto-so-no-final.png)

É essa diferença que a skill cria: o agente pergunta antes de agir, como um profissional de segurança faria.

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

## 💡 O que aprendi

Eu achava, como muita gente, que o que torna um agente de IA inteligente é estar conectado à internet e poder buscar informação em qualquer lugar. Com este projeto, aprendi que o comportamento do agente depende muito de como a gente o instrui, prepara e refina.

Nenhum modelo foi treinado aqui. O Hermes roda no meu computador e usa um modelo gratuito na nuvem, e ainda assim, com a skill, ele agiu de forma mais profissional que o Gemini, um modelo muito maior. A skill não deu ao agente mais conhecimento. Ela deu um método: perguntar antes de agir, separar fatos de suposições e explicar o porquê de cada correção.

Mas a skill não substitui a revisão humana. Mesmo seguindo o roteiro, o agente citou uma sub-técnica do MITRE ATT&CK que não existe. O modelo traz o conhecimento, a skill traz o método, e a pessoa continua responsável por conferir.

Na minha opinião, as skills vão fazer uma diferença ainda maior no futuro. Ataque e defesa evoluem o tempo todo, e o jeito de usar IA em segurança vai evoluir junto. Treinar um modelo de novo leva meses, mas uma skill é um arquivo de texto que pode ser atualizado no mesmo dia em que surge uma técnica nova. Como quem ataca também pode usar IA e skills, quem defende precisa manter as suas sempre atualizadas para ficar à frente dessa evolução.

---

## 👩‍💻 Autora

**Jessica Maia De Oliveira** · [GitHub](https://github.com/FarasJess)
