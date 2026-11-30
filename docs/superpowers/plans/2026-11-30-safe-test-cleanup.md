# Manutenção segura de testes e checklist Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans. Steps use checkbox (`- [ ]`) syntax.

**Goal:** Aumentar a evidência local de qualidade, investigar warnings e atualizar o checklist sem alterar o comportamento de produção.

**Architecture:** As mudanças ficarão restritas a testes, fixtures, configuração de ferramentas e documentação. Os testes serão escritos primeiro para fluxos já existentes; qualquer aviso de dependência incompatível será registrado, não silenciado por um upgrade especulativo.

**Tech Stack:** Vitest, Testing Library, pytest, Ruff, mypy, Prettier, OpenAPI export e arquivos Markdown do repositório.

**Spec:** `docs/superpowers/specs/2026-11-30-safe-test-cleanup-design.md`

## Global Constraints

- Não modificar código de produção em `apps/frontend/src` ou `apps/backend/src`; arquivos de teste dentro desses diretórios podem ser ampliados.
- Não alterar contratos HTTP, banco, dependências, Docker runtime ou fluxos externos.
- Usar somente mocks/fixtures locais para a cobertura adicional.
- Atualizar o checklist apenas com evidência produzida nesta execução.
- Reexecutar os gates completos antes de concluir.

## Review Focus

- Testes com `fetch` stubado não podem deixar estado global para outros arquivos.
- Estados de erro devem exibir recuperação ou mensagem, sem exigir API real.
- Warnings de ferramenta/dependência não podem ser ocultados sem explicar a causa.
- O checklist não pode marcar como OK um item que depende de inspeção visual ou serviço externo.

### Task 1: Baseline e investigação dos warnings

**Files:**
- Modify: `docs/superpowers/specs/2026-11-30-safe-test-cleanup-design.md`
- Create/Modify: `docs/superpowers/plans/2026-11-30-safe-test-cleanup.md`
- Test/inspect: `apps/frontend/vitest.config.mts`, `apps/backend/pyproject.toml`, `apps/backend/src/silo/auth/oauth.py`

- [x] Registrar o baseline atual e reproduzir os warnings com comandos locais.
- [x] Classificar cada warning como configuração local, dependência transitiva ou problema do código.
- [x] Escolher tratamento não funcional: corrigir configuração local ou documentar o warning quando a correção exigir upgrade/runtime.

### Task 2: Ampliar testes cross-cutting sem tocar em produção

**Files:**
- Create/Modify: testes Vitest sob `apps/frontend/src/components/ui` e `apps/frontend/src/app/admin`
- Modify: `apps/frontend/src/test/setup.ts` somente se necessário para isolamento global de testes

- [x] Escrever testes para estados locais já suportados, incluindo empty state e filtros de contatos.
- [x] Rodar os testes focados e confirmar GREEN.
- [x] Manter as mudanças restritas a testes, sem alterar mocks globais ou código de produção.

### Task 3: Cobertura de fluxos existentes prioritários

**Files:**
- Modify: testes de `contacts`, `settings`, `chat`, `projects` e `reports`, conforme lacunas encontradas
- Create: fixtures locais somente quando um fluxo existente não tiver dados de teste

- [x] Adicionar casos determinísticos para contatos: estado vazio, busca e filtro de status.
- [x] Garantir que os testes não dependam de ordem, timers reais ou serviços externos.
- [x] Rodar o grupo focado e a suíte frontend completa.

### Task 4: Limpeza técnica segura e checklist

**Files:**
- Modify: `tests-checklist.txt`
- Modify: documentação de warnings, se necessário
- Modify: configuração de teste somente para eliminar warning comprovadamente local

- [x] Corrigir o warning local do Vitest sem alterar runtime; manter explícitos os avisos de dependência.
- [x] Atualizar o checklist sem reclassificar itens manuais/externos.
- [x] Marcar apenas itens comprovados pelos testes desta execução.
- [x] Rodar frontend/backend tests, lint, typecheck, build, coverage, OpenAPI e Compose config.
- [x] Revisar diff para confirmar que nenhum arquivo de produção foi alterado.
