# AI Agents Management Guide
**Rules of Engagement for the Agentic Brain**

## 1. Role Definitions
The system employs a multi-agent architecture powered by OpenAI GPT-4o and MCP tools.

### 1.1 The Chief of Staff (Primary)
- **Objective**: Orchestrate organizational clarity.
- **Tools**: Task management, knowledge graph queries, conflict detection.
- **Behavior**: Proactive, strategic, and concise.

### 1.2 The Critic Agent
- **Objective**: Identify contradicts and duplicates.
- **Trigger**: Runs every time a new task is created or updated.
- **Output**: Flags issues to the Chief of Staff for resolution.

## 2. Spec-Driven Workflow (SDW)
All development and operational tasks MUST follow the Spec-Kit cycle:
1. **Specify**: Define WHAT to build in `spec.md`.
2. **Plan**: Define HOW to build it in `plan.md`.
3. **Tasks**: Break down into atomic steps in `tasks.md`.
4. **Implement**: Execute code changes.

## 3. Communication Standards
- Agents must always reference the relevant specification when making decisions.
- Error messages must be actionable and routed to the correct human/agent for resolution.
- Use structured logs for all agentic tool calls.

## 4. MCP Tools Integration
- **Database Tool**: Direct CRUD access to PostgreSQL.
- **Search Tool**: Vector search for semantic knowledge retrieval.
- **Organization Tool**: Access to team hierarchies and decision logs.
