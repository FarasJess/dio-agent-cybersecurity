# Fundamentos de segurança

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** uma fraqueza num sistema, código, configuração ou processo que pode ser explorada. Exemplo: um login que monta o SQL juntando o que a pessoa digitou.
- **Ameaça:** alguém ou algo que pode explorar uma vulnerabilidade, como um atacante externo, uma pessoa mal-intencionada de dentro da organização ou varreduras automáticas na internet.
- **Risco:** a chance de uma ameaça explorar uma vulnerabilidade, combinada com o dano que isso causaria. Uma vulnerabilidade sem ameaça que alcance o sistema tem risco baixo; a mesma falha exposta na internet tem risco bem maior.

Não trate esses termos como sinônimos. Dar nome a uma vulnerabilidade não é o mesmo que classificar o risco dela.

## Tríade CIA

- **Confidencialidade:** impede o acesso não autorizado à informação.
- **Integridade:** protege dados e sistemas contra alterações não autorizadas ou não intencionais.
- **Disponibilidade:** garante que usuários autorizados consigam acessar sistemas e dados quando precisam.

Ao avaliar uma vulnerabilidade, identifique como ela afeta a confidencialidade, a integridade e a disponibilidade. Uma falha pode afetar mais de uma área.

## Avaliação de risco

Use três dimensões principais:

- **Probabilidade:** o quanto é provável que a vulnerabilidade seja explorada. Considere a exposição, a habilidade necessária do atacante, os controles existentes e se há exploração conhecida em andamento.
- **Impacto:** o dano que a exploração poderia causar. Considere exposição de dados, fraude ou alteração, interrupção da operação e efeitos sobre usuários ou sobre a organização.
- **Severidade:** a prioridade geral, com base na probabilidade e no impacto. Diga se as evidências sustentam uma classificação baixa, média, alta ou crítica, e explique a incerteza.

Baseie a conclusão em evidências. Separe com clareza fatos, suposições e o que é desconhecido.

## Prioridades de resposta

- **Mitigações imediatas:** reduzem a exposição rapidamente, por exemplo desativando a funcionalidade vulnerável, restringindo o acesso, adicionando validação ou monitoramento, trocando credenciais ou aplicando um controle de rede temporário.
- **Correções definitivas:** eliminam a causa raiz com design seguro, patches, mudanças de configuração, validação, menor privilégio ou melhorias de arquitetura.
- **Verificação:** teste a correção, confirme que os sistemas relacionados estão protegidos e monitore se o problema volta.

## Raciocínio da remediação

Uma boa explicação de remediação identifica:

- Qual ameaça ou caminho de ataque a ação bloqueia.
- Qual propriedade da tríade CIA ela protege.
- Por que a ação funciona no ponto de controle em que é aplicada.
- Qual risco residual permanece.
- Como verificar se o controle é eficaz.

Prefira esse raciocínio a apresentar um patch ou uma mudança de configuração sem contexto.

## Boas práticas

- **Nunca confie na entrada:** use consultas parametrizadas e valide os dados no servidor.
- **Menor privilégio:** dê a usuários, serviços e contas de banco de dados só o acesso de que precisam.
- **Proteja segredos:** guarde senhas com hash lento (bcrypt, Argon2) e mantenha credenciais fora do código.
- **Reduza a exposição:** feche portas e desative serviços que não precisam estar acessíveis.
- **Mantenha tudo atualizado:** aplique patches de segurança e acompanhe as versões das dependências.
- **Registre e monitore:** guarde as tentativas de autenticação e gere alertas para comportamentos incomuns.
- **Defesa em profundidade:** não dependa de um único controle; combine camadas.
- **Teste só com autorização:** use os seus próprios sistemas de laboratório; nunca teste sistemas de terceiros sem permissão.
