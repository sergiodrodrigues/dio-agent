# Fundamentos de segurança da informação

Este material explica conceitos básicos de segurança da informação para estudantes iniciantes. Segurança não é apenas tecnologia: envolve pessoas, processos e sistemas, e busca reduzir riscos de forma contínua.

## Tríade CID: confidencialidade, integridade e disponibilidade

A tríade CID (em inglês, CIA: *Confidentiality, Integrity, Availability*) reúne três objetivos comuns de segurança:

- **Confidencialidade:** somente pessoas ou sistemas autorizados podem acessar uma informação. Exemplo: restringir o acesso a dados de clientes e protegê-los com controles de acesso e criptografia.
- **Integridade:** a informação permanece correta e só é alterada de forma autorizada. Exemplo: registrar e validar alterações em um cadastro para evitar mudanças indevidas ou acidentais.
- **Disponibilidade:** sistemas e informações ficam acessíveis quando pessoas autorizadas precisam deles. Exemplo: manter cópias de segurança e um plano de recuperação para falhas.

Uma medida pode ajudar em mais de um objetivo. Por exemplo, controle de acesso reduz alterações indevidas e também protege a confidencialidade. Nem todo problema afeta os três objetivos da mesma forma.

## Ameaça, vulnerabilidade e risco

- **Ameaça:** algo que pode causar dano a um ativo. Pode ser uma ação maliciosa, um erro humano, uma falha técnica ou um evento físico, como incêndio ou falta de energia.
- **Vulnerabilidade:** uma fraqueza que pode ser aproveitada por uma ameaça ou causar um incidente. Pode estar em software desatualizado, configuração incorreta, processo inadequado ou falta de treinamento.
- **Risco:** a possibilidade de um evento causar consequências negativas, considerando sua probabilidade e seu impacto no contexto. O risco depende, entre outros fatores, das ameaças, vulnerabilidades e valor do ativo. Não existe uma única fórmula universal que sirva para toda avaliação.

### Exemplo

Uma aplicação guarda dados pessoais. Uma falha conhecida sem correção é uma vulnerabilidade. O acesso não autorizado é uma ameaça. O risco é a possibilidade de os dados serem expostos e o impacto que isso teria para as pessoas e para a organização.

Corrigir a falha, limitar quem pode acessar os dados e monitorar eventos relevantes pode reduzir o risco. Nenhuma medida garante risco zero; o objetivo é reduzi-lo e estar preparado para responder.

## Boas práticas

### Para contas e dispositivos

- Use senhas longas, únicas para cada serviço e guardadas em um gerenciador confiável.
- Ative autenticação multifator sempre que disponível; prefira métodos resistentes a phishing quando houver essa opção.
- Instale atualizações de segurança em sistemas, aplicativos e dispositivos.
- Use bloqueio de tela e permissões adequadas; evite trabalhar no dia a dia com privilégios administrativos sem necessidade.
- Faça cópias de segurança importantes e teste periodicamente se elas podem ser restauradas.

### Para dados e trabalho em equipe

- Conceda a cada pessoa somente o acesso necessário para sua função e revise permissões quando elas mudarem.
- Proteja dados sensíveis durante o armazenamento e a transmissão, usando mecanismos aprovados pela organização.
- Compartilhe informações por canais autorizados e confirme destinatários antes de enviar dados importantes.
- Desconfie de pedidos inesperados de senha, códigos de autenticação ou transferência de dados; confirme solicitações por um canal conhecido.
- Registre e comunique incidentes rapidamente, seguindo o processo da organização. Não tente esconder ou investigar por conta própria algo que possa aumentar o impacto.

### Para desenvolvimento e operação de sistemas

- Valide dados de entrada e trate erros de forma segura; não exponha senhas, tokens ou dados pessoais em mensagens, registros ou repositórios.
- Mantenha dependências e configurações atualizadas, e remova serviços e permissões que não são necessários.
- Faça revisão, testes e monitoramento proporcionais ao risco do sistema.
- Tenha um processo para corrigir vulnerabilidades e comunicar problemas com responsabilidade.

## Como pensar sobre um risco

Ao avaliar uma situação, pergunte:

1. Qual ativo precisa ser protegido e por quê?
2. O que poderia causar dano a ele?
3. Que fraquezas poderiam contribuir para o incidente?
4. Qual seria a probabilidade e o impacto?
5. Que controles reduzem o risco e quem é responsável por eles?
6. Como detectar o problema, responder e recuperar o serviço?

As respostas dependem do contexto: uma informação pública e um dado pessoal sensível não exigem necessariamente os mesmos controles.

## Segurança responsável

Pratique apenas em equipamentos próprios, laboratórios isolados ou ambientes para os quais você tenha autorização explícita e escopo definido. Não teste sistemas, redes ou contas de terceiros. Quando surgir uma dúvida sobre uma atividade, confirme primeiro se ela está autorizada e siga as regras do ambiente.

## Em resumo

- Ameaça é uma possível fonte de dano; vulnerabilidade é uma fraqueza; risco considera a possibilidade e o impacto do dano no contexto.
- Confidencialidade, integridade e disponibilidade são objetivos que ajudam a avaliar o que proteger.
- Boas práticas reduzem riscos, mas segurança exige revisão, preparo e resposta contínuos.
