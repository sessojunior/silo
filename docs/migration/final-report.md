# Relatório final da migração

Atualizado em 25/11/2026.

## Estado atual

O backend Python/FastAPI é a implementação canônica da API, do worker e do
assistente. Os contratos gerados e as migrações estão versionados no
repositório. A validação local mais recente apresentou:

- 703 testes de backend passando e 6 pulados;
- 138 testes de frontend passando;
- Ruff, formatação, mypy e OpenAPI sem erros;
- configurações dos Compose de desenvolvimento e deploy válidas.

## Pendências externas

Estas validações não devem ser consideradas concluídas apenas pelo CI local:

- GPU/Qwen e embeddings em hardware de produção;
- SMTP/OTP com serviço real;
- Kafka real, offsets, lag e DLQ;
- smoke test completo após o deploy;
- backup/restauração do banco e validação do rollback.

O detalhamento operacional está em [`deploy.txt`](../../deploy.txt) e as
evidências de testes estão em [`tests-checklist.txt`](../../tests-checklist.txt).

## Referências

- [`docs/backend.md`](../backend.md)
- [`docs/deploy.md`](../deploy.md)
- [`docs/ai-assistant.md`](../ai-assistant.md)
- [`docs/migration/ai/model-run-status-semantics.yaml`](ai/model-run-status-semantics.yaml)
