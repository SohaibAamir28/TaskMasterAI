# Technical Video Script (Stack & Architecture)
**Duration: Max 60 Seconds**

## [0:00-0:15] The Stack
**Visual**: Diagram showing Next.js 16, FastAPI, and SQLModel.
**Narration**: Our architecture is built for speed and type-safety. Next.js 16 on the frontend, powered by a FastAPI/SQLModel backend.

## [0:15-0:35] Agentic Core
**Visual**: Code snippet of an MCP tool call and the GPT-4o prompt.
**Narration**: We utilize OpenAI GPT-4o with Model Context Protocol. This allows our agents to securely query the Knowledge Graph and PostgreSQL state.

## [0:35-0:55] Cloud Native
**Visual**: Kubernetes manifest and a quick shot of the GKE dashboard.
**Narration**: Deployed on GKE, our event-driven backbone uses Kafka and Dapr for horizontal scalability and resilient pub/sub communication.

## [0:55-0:60] Conclusion
**Visual**: GitHub Repo showing the spec-driven folders.
**Narration**: Production-ready, spec-driven, and built to scale. TaskMasterAI.
