# n8n LLM Automation Workflows

Sanitized, reusable **n8n** workflow templates integrating local LLMs (**Ollama**) and cloud LLMs (**Claude / OpenAI**) with enterprise backends over authenticated webhooks and REST APIs.

## Problem

Enterprise backends (such as ASP.NET MVC or legacy transactional services) should not block request threads or couple business logic directly to slow, non-deterministic LLM APIs.

## Architecture

```text
Backend Service ─▶ Webhook Listener ─▶ Payload Sanitizer ─▶ Ollama / Cloud LLM
                                                                   │
                                                                   ▼
   Target Callback API ◀── Retry / Error Router ◀── JSON Schema Validator
```

## Workflows Included

1. **`workflows/01-ollama-document-triage.json`**  
   Receives an incoming JSON payload via authenticated webhook, sanitizes input fields, invokes a local **Ollama** model (`format: "json"`), validates required keys, and posts the result back to a callback URL.
2. **`workflows/02-cloud-llm-structured-extraction.json`**  
   Orchestrates structured extraction through a cloud LLM API with deterministic system instructions, markdown-fence stripping, validation branching, and an error-notification path.
3. **`workflows/03-crm-lead-enrichment-router.json`**  
   Scores and categorizes incoming inbound lead payloads using an LLM and routes qualified leads to downstream CRM webhook endpoints.

## Setup

1. Copy `.env.example` to `.env` and fill in your local or cloud credentials.
2. Open your self-hosted **n8n** instance → **Workflows** → **Import from File** and select any JSON blueprint under `workflows/`.
3. Configure your HTTP header authentication credential for the webhook callback endpoint.
4. Test with the sample payload in `samples/sample_webhook_payload.json`:
   ```bash
   curl -X POST http://localhost:5678/webhook/document-triage \
     -H "Content-Type: application/json" \
     -d @samples/sample_webhook_payload.json
   ```

## What This Demonstrates

- **Event-Driven Decoupling:** Keeps LLM latency and retries outside core application controllers.
- **Data Governance:** Routes sensitive internal records through on-prem Ollama while reserving cloud APIs for complex unstructured tasks.
- **Production Error Handling:** Explicit validation gates and dead-letter/error callback branches.
