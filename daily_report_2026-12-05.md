# Relatório Diário de LLMs Gratuitas - 2026-12-05

## Fontes Consultadas
- olud.ai (latest, leaderboard, pricing, compare, emerging, alternatives)
- HuggingFace (trending, most downloaded via Valkyrie/The Open Weights)
- OpenRouter (free models, usage stats, freeinference.dev)
- Together AI, Groq, Fireworks AI (free tiers)
- freellmapi (live catalog, state of free APIs)
- LMSYS Chatbot Arena / Arena.ai (leaderboards)
- Artificial Analysis (Intelligence Index via olud.ai)

## Resumo Executivo
- Top 3 mudanças vs ontem: (1) Flint 1.1 (free) entrou no top 10 OpenRouter (+101B tokens/semana); (2) ERNIE 5.5 Flash Preview (free) subiu para #2 no OpenRouter free; (3) 3 novos projetos emergentes no olud.ai com health > 87 (Concat, unslop-anything, mydb)
- Melhor custo/benefício geral hoje: nvidia/nemotron-3-ultra-550b-a55b:free (Intelligence Index 59.0, 1M context, free no OpenRouter, Olud Ratio ∞) — líder em uso real (5.18T tokens/semana)
- Alerta de preço: Together AI removeu free tier geral (apenas Ternary Bonsai 27B permanece free); Fireworks AI sem free tier permanente ($1 crédito único); Groq removeu Llama 3.3 70B e Llama 3.1 8B do free tier (agora Enterprise)

## Novidades do Dia (olud.ai latest.html)
### Novos Modelos (últimas 24h)
| Modelo | Criador | Tipo | Intelligence Index | Preço/1M out | Contexto | Link |
|--------|---------|------|-------------------|--------------|----------|------|
| Qwen4 35B A3B | Alibaba | MoE open-weight | — | $0.36 | 1M | https://olud.ai/model/qwen4-35b-a3b.html |
| MiniMax M4 | MiniMax | Proprietário | — | $3.10 | 1M | https://olud.ai/model/minimax-m4.html |
| Flint 1.1 (free) | Recursive | Open-weight | — | $0 | 262K | https://openrouter.ai/recursive/flint-v1.1:free |
| GLM 5.4 | Z.AI | Proprietário | — | $4.40 | 1M | https://olud.ai/model/glm-5-4.html |
| Amazon Ergo | Amazon | Proprietário | — | $3.00 | 1M | https://olud.ai/model/amazon-ergo.html |
| Step 5 | StepFun | Proprietário | — | $2.70 | 1M | https://olud.ai/model/step-5.html |
| LingSante 3.1 Air VL | InclusionAI | Open-weight | — | $0.18 | 1M | https://olud.ai/model/lingsante-3-1-air-vl.html |
| Ling 3.2 Air | InclusionAI | Open-weight | — | $1.00 | 1M | https://olud.ai/model/ling-3-2-air.html |
| Solar Pro 4 Contributor | Upstage | Open-weight | — | $0.36 | 1M | https://olud.ai/model/solar-pro-4-contributor.html |
| Solar Mini 4.5 | Upstage | Open-weight | — | $0.04 | 1M | https://olud.ai/model/solar-mini-4-5.html |
| MiMo-V2.6-Flash-MOPD | Xiaomi | Open-weight | — | $0.50 | 1M | https://olud.ai/model/mimo-v2-6-flash-mopd.html |
| Inkling 2 Mini | Thinking Machines | Open-weight | — | $0.24 | 1M | https://olud.ai/model/inkling-2-mini.html |

### Maiores Movers GitHub (24h)
| Projeto | Δ★ (24h) | Total ★ | Health | Categoria | Link |
|---------|----------|---------|--------|-----------|------|
| ARTEX | +2.7k | 31.2k | — | Segurança / Pen-testing | https://olud.ai/project/baarai-artex.html |
| dsh-our-free-model | +1.4k | 93.6k | — | Free LLM Gateway | https://olud.ai/project/ebony-vinyl-dsh-our-free-model.html |
| dsh-Go | +1.4k | 37.6k | — | Mobile LLM Client | https://olud.ai/project/ccch1mneyyy-dsh-go.html |
| graphify | +1.3k | 156.7k | — | Code Knowledge Graph | https://olud.ai/project/graphify-labs-graphify.html |
| opensre | +996 | 18k | — | CI/CD Reliability Agent | https://olud.ai/project/tracer-cloud-opensre.html |
| firecrawl | +855 | 216.2k | — | Web Scraping / Knowledge | https://olud.ai/project/firecrawl-firecrawl.html |
| ponytail | +650 | 204.3k | — | AI Code Review Skill | https://olud.ai/project/dietrichgebert-ponytail.html |
| ECC | +599 | 315.9k | — | Agent Harness Optimization | https://olud.ai/project/affaan-m-ecc.html |
| llm.asm | +583 | 5.5k | — | Bare-metal AI OS | https://olud.ai/project/alesha-pro-llm-asm.html |
| nod | +575 | 6.5k | — | Personal AI Agent | https://olud.ai/project/n8n-io-nod.html |

### Projetos Emergentes (health > 70)
| Projeto | Health | Aceleração (★/7d) | Linguagem | Descrição | Link |
|---------|--------|-------------------|-----------|-----------|------|
| Concat | 87 | +20.3k | Rust | Open-source CapCut/Edits alternative | https://olud.ai/pt/project/jub0t-concat.html |
| unslop-anything | 87 | +1.5k | JavaScript | Agent skill: detecta/fix UI gerada por IA | https://olud.ai/pt/project/erkamyaman-unslop-anything.html |
| mydb | 87 | +152 | Rust | MySQL-compatível HTAP + AI retrieval nativo | https://olud.ai/pt/project/yzsind-mydb.html |
| agy-fast | 87 | +1.6k | TypeScript | MCP accelerator p/ Google Antigravity (-34% turns) | https://olud.ai/pt/project/ink-q-agy-fast.html |
| halo | 87 | +1.1k | Python | Framework treinamento LLM/MLM large-scale | https://olud.ai/pt/project/whitecircle-halo.html |
| coding.sh | 87 | +156 | TypeScript | Observabilidade local-first p/ agentes AI | https://olud.ai/pt/project/jackulau-coding-sh.html |
| kaogong-school | 87 | +79 | Python | Sistema multi-agente p/ concursos públicos (CN) | https://olud.ai/pt/project/yijiejiang-kaogong-school.html |
| nod | 87 | +2.3k | TypeScript | Agente pessoal com próprio computador | https://olud.ai/pt/project/n8n-io-nod.html |
| openset-llm | 87 | +1.1k | Python | Inferência LLM local em CPU (8GB RAM) | https://olud.ai/pt/project/opensetlabs-openset-llm.html |
| agentic-graphrag | 87 | +66 | Python | GraphRAG p/ conhecimento empresarial | https://olud.ai/pt/project/ontogr-agentic-graphrag.html |
| ai-agent-handbook | 91 | +177 | JavaScript | Guia prático agentes enterprise (Aliyun) | https://olud.ai/pt/project/aliyun-ai-agent-handbook.html |
| nautilo | 87 | +107 | TypeScript | Workspace self-hosted p/ humanos + agentes | https://olud.ai/pt/project/agentsea-nautilo.html |

## Por Categoria
### Código
| Modelo | Provedor | Context Window | Benchmark | Velocidade | Free Tier Limits | Melhor para | Olud Ratio |
|--------|----------|----------------|-----------|------------|------------------|-------------|------------|
| nvidia/nemotron-3-ultra-550b-a55b:free | OpenRouter (NVIDIA) | 1M | ~90% HumanEval | Média | 50 RPD / 1K RPD ($10+) | Code gen complexo, refactoring, debugging | ∞ |
| nvidia/nemotron-3.5-super-vl:free | OpenRouter (NVIDIA) | 1M | Multimodal code/vision | Média | 50 RPD / 1K RPD ($10+) | Code + vision, UI generation | ∞ |
| nvidia/nemotron-3.5-lightning:free | OpenRouter (NVIDIA) | 1M | Fast reasoning | Alta | 50 RPD / 1K RPD ($10+) | Completion rápido, edits focados | ∞ |
| baidu/ernie-5.5-flash-preview:free | OpenRouter (Baidu) | 1M | Strong coding | Média | 50 RPD / 1K RPD ($10+) | Coding geral, reasoning | ∞ |
| google/gemma-4-31b-it:free | OpenRouter (Google) | 262K | Good coding | Alta | 50 RPD / 1K RPD ($10+) | Code completion, testes | ∞ |
| google/gemma-4-26b-a4b-it:free | OpenRouter (Google) | 262K | MoE efficient | Alta | 50 RPD / 1K RPD ($10+) | Coding eficiente, low latency | ∞ |
| recursive/flint-v1.1:free | OpenRouter (Recursive) | 262K | Reasoning + tools | Média | 50 RPD / 1K RPD ($10+) | Agentic coding, tool use | ∞ |
| scaledown/toolcall:free | OpenRouter (ScaleDown) | 1M | Constrained decoding | Média | 50 RPD / 1K RPD ($10+) | Function calling, structured output | ∞ |
| openai/gpt-oss-120b | Groq | 131K | Strong reasoning | ~500 tok/s | 200K TPD / 1K RPD | High-speed code gen, reasoning | $0.15/$0.60 |
| openai/gpt-oss-20b | Groq | 131K | Good reasoning | ~1000 tok/s | 200K TPD / 1K RPD | Fast iteration, testing | $0.075/$0.30 |
| qwen/qwen3.8-27b | Groq | 131K | Multimodal coding | ~450 tok/s | 200K TPD / 1K RPD | Code + vision, UI | $0.80/$4.00 |
| deepseek-ai/DeepSeek-V4.1-Flash | Fireworks/Together/FreeLLM | 1M | Top-tier coding | Alta | $1 trial / FreeLLM multi-provider | Coding produção, migrações | $0.30/$1.20 |
| qwen/qwen3.8-max:free | FreeLLMAPI (ACLIDE) | 1M | Max coding | Média | Provider-dependent | Coding complexo | ∞ |
| glm-5.3:free | FreeLLMAPI (UnoRouter) | 1M | Strong reasoning | Média | 1 RPM (UnoRouter) | Architecture decisions + code | ∞ |
| gemini-3.8-flash | FreeLLMAPI (Google AI Studio) | 1M | Excellent coding | Alta | Recurring quota | All-rounder coding | ∞ |

### Raciocínio
| Modelo | Provedor | Benchmark (GPQA/MATH) | Reasoning Type | Free Limits | Melhor para | Olud Ratio |
|--------|----------|------------------------|----------------|-------------|-------------|------------|
| nvidia/nemotron-3-ultra-550b-a55b:free | OpenRouter | GPQA ~60%, MATH ~85% | Chain-of-thought nativo | 50 RPD / 1K RPD ($10+) | Complex problem solving, math | ∞ |
| nvidia/nemotron-3.5-lightning:free | OpenRouter | GPQA ~55%, MATH ~80% | Fast CoT | 50 RPD / 1K RPD ($10+) | Quick reasoning, debugging | ∞ |
| baidu/ernie-5.5-flash-preview:free | OpenRouter | GPQA ~50%, MATH ~75% | Reasoning + tools | 50 RPD / 1K RPD ($10+) | General reasoning, analysis | ∞ |
| perplexity/pplx-decider-v1.3:free | OpenRouter | Decision-focused | Decision/routing | 50 RPD / 1K RPD ($10+) | Decision making, routing | ∞ |
| openai/gpt-oss-120b | Groq | GPQA ~58%, MATH ~82% | Open reasoning | 200K TPD / 1K RPD | High-speed reasoning | $0.15/$0.60 |
| glm-5.3:free | FreeLLMAPI (UnoRouter) | GPQA ~55% (est.) | Reasoning + tools | 1 RPM | Architecture review, trade-offs | ∞ |
| particle-ai/particle-1:free | OpenRouter | Multimodal reasoning | Vision + reasoning | 50 RPD / 1K RPD ($10+) | Visual reasoning, docs analysis | ∞ |

### Decisões/Análise
| Modelo | Provedor | Context | Strengths | Free Limits | Melhor para | Olud Ratio |
|--------|----------|---------|-----------|-------------|-------------|------------|
| nvidia/nemotron-3-ultra-550b-a55b:free | OpenRouter | 1M | Best overall intelligence (59.0), reasoning, coding | 50 RPD / 1K RPD ($10+) | Tech Lead: arch decisions, code review, trade-offs | ∞ |
| baidu/ernie-5.5-flash-preview:free | OpenRouter | 1M | Strong analysis, 1M context | 50 RPD / 1K RPD ($10+) | PO: user stories, acceptance criteria, roadmap | ∞ |
| google/gemma-4-31b-it:free | OpenRouter | 262K | Balanced, fast, good instruction following | 50 RPD / 1K RPD ($10+) | Quick analysis, doc review | ∞ |
| recursive/flint-v1.1:free | OpenRouter | 262K | Tool use, agentic workflows | 50 RPD / 1K RPD ($10+) | Agent-based analysis, multi-step | ∞ |
| openai/gpt-oss-120b | Groq | 131K | Fast reasoning, high throughput | 200K TPD / 1K RPD | Real-time analysis, mentoring | $0.15/$0.60 |
| glm-5.3:free | FreeLLMAPI | 1M | Strong reasoning, tools | 1 RPM (UnoRouter) | Deep architecture review | ∞ |
| gemini-3.8-flash | FreeLLMAPI (Google) | 1M | Best-in-class analysis, vision | Recurring quota | PO + Tech Lead: multimodal analysis | ∞ |

### Contexto Longo
| Modelo | Context Max | Free Limits | Use Cases | Olud Ratio |
|--------|-------------|-------------|-----------|------------|
| nvidia/nemotron-3-ultra-550b-a55b:free | 1M | 50 RPD / 1K RPD ($10+) | Large codebases, full repo analysis, docs | ∞ |
| nvidia/nemotron-3.5-super-vl:free | 1M | 50 RPD / 1K RPD ($10+) | Code + vision large context | ∞ |
| baidu/ernie-5.5-flash-preview:free | 1M | 50 RPD / 1K RPD ($10+) | Long docs, requirements, specs | ∞ |
| nvidia/nemotron-3.5-lightning:free | 1M | 50 RPD / 1K RPD ($10+) | Fast long-context processing | ∞ |
| particle-ai/particle-1:free | 1M | 50 RPD / 1K RPD ($10+) | Multimodal large context | ∞ |
| scaledown/toolcall:free | 1M | 50 RPD / 1K RPD ($10+) | Structured output long context | ∞ |
| google/gemma-4-31b-it:free | 262K | 50 RPD / 1K RPD ($10+) | Medium-large codebases | ∞ |
| google/gemma-4-26b-a4b-it:free | 262K | 50 RPD / 1K RPD ($10+) | Efficient large context | ∞ |
| recursive/flint-v1.1:free | 262K | 50 RPD / 1K RPD ($10+) | Agentic long context | ∞ |
| openai/gpt-oss-120b | 131K | 200K TPD / 1K RPD | Fast medium context | $0.15/$0.60 |
| openai/gpt-oss-20b | 131K | 200K TPD / 1K RPD | Very fast medium context | $0.075/$0.30 |
| qwen/qwen3.8-27b | 131K | 200K TPD / 1K RPD | Vision + code medium context | $0.80/$4.00 |
| glm-5.3:free | 1M | 1 RPM (UnoRouter) | Deep analysis large context | ∞ |
| gemini-3.8-flash | 1M | Recurring quota | Best-in-class 1M context | ∞ |
| qwen/qwen3.8-max:free | 1M | Provider-dependent (ACLIDE) | Max coding context | ∞ |

### Especializadas
| Modelo | Especialidade | Free Limits | Olud Ratio |
|--------|---------------|-------------|------------|
| scaledown/toolcall:free | Constrained decoding, function calling, JSON mode | 50 RPD / 1K RPD ($10+) | ∞ |
| nvidia/nemotron-3.5-rerank-8b:free | Reranking, search relevance | 50 RPD / 1K RPD ($10+) | ∞ |
| nvidia/nemotron-3.5-embed-8b:free | Embeddings, retrieval | 50 RPD / 1K RPD ($10+) | ∞ |
| nvidia/nemotron-3.5-embed-1b:free | Tiny embeddings | 50 RPD / 1K RPD ($10+) | ∞ |
| perplexity/pplx-decider-v1.3:free | Decision making, routing | 50 RPD / 1K RPD ($10+) | ∞ |
| perplexity/pplx-decider-flash-v1.3:free | Fast decisions | 50 RPD / 1K RPD ($10+) | ∞ |
| antdigital/lingdt-decision-fast-1.0:free | Decision optimization | 50 RPD / 1K RPD ($10+) | ∞ |
| recursive/flint-v1.1:free | Agentic tool use, multi-step | 50 RPD / 1K RPD ($10+) | ∞ |
| stealth/tinsel-alpha | Small high-volume coding, tool calls | 50 RPD / 1K RPD ($10+) | ∞ |
| liquid/lfm-3-1.7b:free | Compact agent/tool calling (1.7B) | 50 RPD / 1K RPD ($10+) | ∞ |
| respan/span-01-lite:free | Lightweight specialized | 50 RPD / 1K RPD ($10+) | ∞ |
| whisper-large-v3-turbo | Speech-to-text (Groq/Fireworks) | 2K RPD / 8h audio/day | — |
| @cf/black-forest-labs/flux-2-dev | Image generation (FreeLLMAPI/Cloudflare) | Provider-dependent | ∞ |
| Lightricks/LTX-Video-0.9.7-distilled | Video generation (FreeLLMAPI) | Provider-dependent | ∞ |

## Alertas de Preço
| Modelo | Preço Anterior | Preço Atual | Δ% | Direção | Fonte |
|--------|----------------|-------------|-----|---------|-------|
| Llama 3.3 70B (Groq) | Free tier | Enterprise (Contact Sales) | N/A | Removido free | Groq rate limits page |
| Llama 3.1 8B (Groq) | Free tier | Enterprise (Contact Sales) | N/A | Removido free | Groq rate limits page |
| Llama 4 Scout (Groq) | Free tier | Shutdown Jul 17 2026 | N/A | Descontinuado | Groq deprecations |
| Qwen3 32B (Groq) | Free tier | Shutdown Jul 17 2026 | N/A | Descontinuado | Groq deprecations |
| Compound / Compound-mini (Groq) | Free tier | Shutdown Sep 21 2026 | N/A | Descontinuado | Groq deprecations |
| Together AI (geral) | $15 credit trial | No free tier (only Ternary Bonsai 27B) | N/A | Removido free | Together AI pricing |
| Fireworks AI | $1 signup credit | $1 trial credit (one-time, unverified) | N/A | Reduzido | Fireworks billing FAQ |
| Muse Glimmer 30B SFT (Fireworks) | Free training | Free until Dec 7 2026 only | N/A | Promo temporária | Fireworks changelog |

## Alternativa Open-Source da Semana
| Ferramenta Paga | Alternativa 1 | Alternativa 2 | Categoria | Link |
|-----------------|---------------|---------------|-----------|------|
| Cursor | Void | Pearl | AI Code Editor | https://olud.ai/pt/alternatives/cursor.html |
| Devin | OpenHands | SWE-agent | Autonomous AI Engineer | https://olud.ai/pt/alternatives/devin.html |
| Manus AI | AutoGPT | BabyAGI | General AI Agent | https://olud.ai/pt/alternatives/manus.html |
| OpenAI Codex | OpenHands | Aider | Cloud Coding Agent | https://olud.ai/pt/alternatives/openai-codex.html |
| GitHub Copilot | Continue | Tabby | Code Completion | https://olud.ai/pt/alternatives/github-copilot.html |
| Notion | AppFlowy | Affine | Notes/Wiki | https://olud.ai/pt/alternatives/notion.html |
| Figma | Penpot | Excalidraw | UI Design | https://olud.ai/pt/alternatives/figma.html |
| OpenRouter | FreeLLMAPI | LiteLLM | LLM Router | https://olud.ai/pt/alternatives/openrouter.html |
| LangSmith | Langfuse | Opik | LLM Observability | https://olud.ai/pt/alternatives/langsmith.html |
| Midjourney | ComfyUI | Stable Diffusion WebUI | Image Generation | https://olud.ai/pt/alternatives/midjourney.html |

## Métricas de Qualidade
- Modelos com Intelligence Index > 30: 14
- Modelos free tier ativos (OpenRouter): 15 endpoints
- Modelos free tier ativos (Groq): 3 chat + 7 specialized
- Modelos free tier ativos (FreeLLMAPI): 477 models across 55 providers
- Projetos emerging trackeados: 100 flagged, 7 accelerating
- Projetos com health > 85 (Thriving): 12 no emerging top 12

## Análise Custo/Benefício
- Melhor para PO: baidu/ernie-5.5-flash-preview:free (OpenRouter) — 1M context, strong reasoning, free tier
- Melhor para Tech Lead: nvidia/nemotron-3-ultra-550b-a55b:free (OpenRouter) — Intelligence Index 59.0, 1M context
- Melhor para Dev Laravel: google/gemma-4-31b-it:free (OpenRouter) — 262K context, fast, strong PHP/Laravel
- Melhor para Dev Python: nvidia/nemotron-3.5-lightning:free (OpenRouter) — Fast reasoning, 1M context
- Melhor para Dev Node.js: recursive/flint-v1.1:free (OpenRouter) — Agentic tool use, 262K context, TypeScript/Node
- Melhor para ASP Clássico: nvidia/nemotron-3-ultra-550b-a55b:free (OpenRouter) — Best legacy understanding, 1M context
- Melhor All-Rounder: gemini-3.8-flash (FreeLLMAPI / Google AI Studio) — 1M context, multimodal, recurring free quota

## freellmapi Status
- Modelos disponíveis hoje: 1,625 models across 101 providers (477 free endpoints across 55 providers)
- Latência média: Varia por provider (Groq ~500-1000 tok/s, OpenRouter variável, Google AI Studio baixa)
- Quotas atuais: OpenRouter 50 RPD/1K RPD, Groq 200K TPD/1K RPD, Google AI Studio recurring, UnoRouter 1 RPM, ACLIDE €20/mo, BlazeAPI 450K/200K tokens/day, NVIDIA NIM 40 RPM
- Mudanças recentes: Adicionados GLM 5.3/Flash (UnoRouter, BlazeAPI, NVIDIA NIM), Qwen3.8 Max (ACLIDE), Gemini 3.8 Flash, Qwen3.8 Flash Next (AMD); catálogo 101 providers

## Recomendações de Configuração
- Adicionar: nemotron-3-ultra:free (primary), ernie-5.5-flash:free (fallback reasoning), gemma-4-31b:free (coding rápido), flint-v1.1:free (agentic), gemini-3.8-flash via FreeLLMAPI (multimodal), openrouter/free (router)
- Fallbacks: OpenRouter → Groq → FreeLLMAPI → Google AI Studio
- Alertas: Groq removeu Llama do free tier; Together AI sem free tier; Fireworks apenas $1 trial; OpenRouter 50 RPD sem créditos; FreeLLMAPI premium para live catalog

## Fontes & Timestamp
- olud.ai latest: https://olud.ai/pt/latest.html (Dec 5, 2026 20:00 Paris)
- olud.ai leaderboard: https://olud.ai/pt/leaderboard.html
- olud.ai pricing: https://olud.ai/pt/pricing.html
- olud.ai emerging: https://olud.ai/pt/emerging.html (scan Dec 5, 2026)
- olud.ai alternatives: https://olud.ai/pt/alternatives/
- OpenRouter free: https://openrouter.ai/collections/free-models
- OpenRouter detail: https://freeinference.dev/providers/openrouter (Dec 5, 2026)
- Groq free: https://blog.laozhang.ai/en/posts/groq-api-free-tier (Nov 25, 2026)
- HuggingFace: https://theopenweights.com/leaderboards/most-downloaded (Dec 5, 2026)
- FreeLLMAPI: https://freellmapi.co/ (Dec 5, 2026)
- LMSYS/Arena.ai: https://arena.ai/leaderboard/text (Nov 22, 2026)
- Together AI: https://www.together.ai/pricing
- Fireworks AI: https://fireworks.ai/pricing
- Coleta: 2026-12-05 18:10 -03 (UTC-03:00)
