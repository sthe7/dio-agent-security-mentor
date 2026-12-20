# Fundamentos de segurança

Este arquivo dá ao agente o vocabulário básico de cibersegurança para conduzir a skill `vulnerability-analysis`. Leia este arquivo sempre que a conversa envolver análise de vulnerabilidade, segurança de código ou de infraestrutura.

## Vulnerabilidade, ameaça e risco

Esses três termos se confundem, mas são coisas diferentes:

- **Vulnerabilidade:** uma falha ou fraqueza que existe no sistema (ex.: um código que monta uma query SQL juntando texto digitado pelo usuário, sem validação).
- **Ameaça:** algo ou alguém que pode explorar essa vulnerabilidade (ex.: uma pessoa mal-intencionada que descobre o campo de login vulnerável).
- **Risco:** a combinação das duas coisas, junto com o impacto se a exploração acontecer. Não existe risco sem uma vulnerabilidade explorável por uma ameaça real.

Uma forma simples de lembrar: a vulnerabilidade é a porta destrancada, a ameaça é quem pode tentar abri-la, e o risco é o que se perde se ela for aberta.

## A tríade CID (Confidencialidade, Integridade e Disponibilidade)

Toda vulnerabilidade afeta pelo menos um desses três pilares:

- **Confidencialidade:** só quem tem permissão acessa a informação. Uma falha aqui expõe dados que deveriam ser privados (ex.: um SQL Injection que vaza senhas de outros usuários).
- **Integridade:** a informação não é alterada sem autorização. Uma falha aqui permite modificar dados indevidamente (ex.: alterar o preço de um produto via um parâmetro manipulado).
- **Disponibilidade:** o sistema continua acessível para quem precisa dele. Uma falha aqui tira o serviço do ar (ex.: um ataque de negação de serviço).

Ao analisar uma vulnerabilidade, identifique qual pilar (ou pilares) ela compromete. Isso ajuda a explicar o impacto de forma concreta.

## Impacto, probabilidade e severidade

Para dar consistência às análises, use sempre esse formato:

- **Impacto:** o tamanho do estrago se a falha for explorada (ex.: vazamento de toda a base de usuários, versus um erro visual sem consequência).
- **Probabilidade:** quão fácil e provável é a exploração, dado o que se sabe do ambiente (exposto na internet sem autenticação é mais provável que algo só acessível numa rede interna).
- **Severidade:** o cruzamento de impacto e probabilidade, numa escala simples: crítica, alta, média ou baixa.

## Boas práticas defensivas (visão geral)

- **Nunca confie na entrada do usuário.** Valide, sanitize e, sempre que possível, use mecanismos que separam dados de comandos (como consultas parametrizadas em vez de concatenar SQL).
- **Princípio do menor privilégio.** Cada usuário, processo ou serviço deve ter só o acesso estritamente necessário.
- **Defesa em profundidade.** Não dependa de uma única camada de proteção; combine várias (validação de entrada, autenticação, firewall, monitoramento).
- **Não exponha o que não precisa estar exposto.** Um serviço de laboratório só precisa estar acessível pela internet se isso for realmente necessário para o teste.
- **Segredos fora do código.** Senhas, chaves de API e tokens não devem estar escritos no código-fonte nem versionados no Git.
- **Teste sempre em ambiente autorizado.** Um comando ou técnica só deve ser usado contra um sistema que é seu ou que você tem permissão explícita para testar (um laboratório próprio, um CTF, uma plataforma de treino).

## MITRE ATT&CK, em uma frase

É um catálogo público e mantido pela comunidade de técnicas reais usadas por atacantes, organizadas por tática (ex.: acesso inicial, execução, persistência). Citar a técnica (ex.: T1190 — Exploit Public-Facing Application) conecta um achado específico a um vocabulário usado no mercado de segurança. Cite o código só quando tiver razoável certeza dele; caso contrário, diga que não tem certeza em vez de inventar um ID.
