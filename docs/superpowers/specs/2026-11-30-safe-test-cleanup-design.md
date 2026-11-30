# Manutenção segura de testes e checklist — Design

## Intenção

Ampliar a evidência automatizada do SILO, investigar os avisos observados nas
execuções locais e atualizar o checklist sem alterar o comportamento da
aplicação.

## Escopo

- adicionar ou reforçar testes usando mocks, fixtures e contratos locais;
- estabilizar isolamento de testes quando isso não tocar o código de produção;
- corrigir apenas avisos de ferramentas/configuração que não mudem o runtime;
- registrar avisos transientes ou de dependências sem escondê-los;
- atualizar `tests-checklist.txt` somente nos itens demonstrados nesta rodada;
- remover documentação duplicada ou desatualizada quando a evidência local
  permitir a correção.

## Fora do escopo

- mudanças em API, banco, permissões, IA, SSE, WebSocket ou lógica de negócio;
- alterações em componentes/páginas de produção para fazer testes passarem;
- atualização de dependências com possível impacto de compatibilidade;
- execução de GPU, SMTP, Kafka, serviços externos ou credenciais reais;
- marcação de itens que exigem inspeção visual, hardware ou integração real.

## Abordagens consideradas

1. Corrigir diretamente a aplicação para satisfazer o checklist. Tem maior
   alcance, mas viola a restrição de não interferir no funcionamento.
2. Criar cobertura ampla de uma só vez. Aumenta a cobertura, mas tende a gerar
   testes frágeis e dificulta identificar regressões.
3. Fazer mudanças fatiadas e não funcionais em testes, ferramentas e
   documentação. É a abordagem escolhida porque preserva o comportamento e
   permite validar cada fatia com os gates existentes.

## Resultado esperado

Ao final, os testes locais terão cobertura adicional dos estados cross-cutting
e de fluxos já existentes, os avisos terão causa registrada e tratamento
justificado, e o checklist refletirá apenas evidências reproduzíveis desta
execução. O worktree deve permanecer sem alterações em produção e todas as
suítes aplicáveis devem passar.
