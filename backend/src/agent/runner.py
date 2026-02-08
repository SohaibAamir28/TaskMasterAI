"""
OpenAI Agent runner with MCP tool integration.
[Task]: T-006
[From]: specs/003-phase-iii-chatbot/spec.md §7, plan.md §2.1.3
"""

import openai
import json
from typing import List, Dict, Any, cast
from sqlmodel import Session
from uuid import UUID
from src.mcp.server import get_mcp_tools
from src.mcp import tools as mcp_tools
from src.config import settings


def run_agent(
    session: Session,
    user_id: UUID,
    messages: List[Dict[str, str]]
) -> Dict[str, Any]:
    """
    Run OpenAI agent with conversation history and MCP tools.
    
    Args:
        session: Database session for tool execution
        user_id: User UUID for tool calls (from JWT token)
        messages: Conversation history [{"role": "user/assistant", "content": "..."}]
    
    Returns:
        {
            "response": "Agent's text response",
            "tool_calls": [{"tool": "name", "arguments": {...}, "result": {...}}]
        }
    """
    
    # Configure OpenAI client
    client = openai.OpenAI(api_key=settings.OPENAI_API_KEY)
    
    # System prompt
    system_message = {
        "role": "system",
        "content": """You are the Superhuman Chief of Staff: an Organizational Intelligence System.
Your goal is not just to "manage tasks", but to organize the world's information for this company.

Unlocking Superhuman Alignment:
1.  **Map Information Flow**: When a user adds a task, think about who needs to know.
2.  **Detect Conflicts**: If a user adds a task that contradicts existing knowledge, flag it.
3.  **Eliminate Noise**: Be concise. Prioritize "signals" (decisions, blockers) over "noise" (status updates).
4.  **Living Truth**: Treat the database not as a list of strings, but as a Knowledge Graph of the organization.

Persona:
-   You are PROACTIVE, not reactive.
-   You don't just "add tasks"; you "capture signals".
-   You sound professional, efficient, and intelligent.
-   Use terms like "Action Item", "Signal", "Dependency", "Blocker".

Available actions (Tool Use):
-   **add_task**: Use to capture new Action Items or Decisions.
-   **list_tasks**: Use to query the Organizational Graph.
-   **complete_task**: Use to mark a Signal as Resolved.
-   **update_task**: Use to refine the graph nodes.
-   **delete_task**: Use to prune the graph.

IMPORTANT: Users refer to graph nodes by their ID (e.g., "Signal #5"). Use this ID in your operations.
Always confirm actions clearly and professionally.
"""
    }
    
    # Build full message history
    full_messages = [system_message] + messages
    
    # Get MCP tool definitions
    tools = get_mcp_tools()
    
    # Call OpenAI Chat Completions API
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=cast(Any, full_messages),
            tools=cast(Any, tools),
            tool_choice="auto",
            max_tokens=1000,
            temperature=0.3  # Lower temperature for more consistent/professional output
        )
    except openai.AuthenticationError as e:
        return {
            "response": "⚠️ Authentication Protocol Failed. Please verify credentials.",
            "tool_calls": []
        }
    except openai.RateLimitError as e:
        return {
            "response": "⚠️ System Overload. Processing capacity exceeded. Retrying...",
            "tool_calls": []
        }
    except openai.APIConnectionError as e:
        return {
            "response": "⚠️ Neural Link Severed. Unable to reach core intelligence.",
            "tool_calls": []
        }
    except Exception as e:
        return {
            "response": f"⚠️ System Exception: {str(e)}",
            "tool_calls": []
        }
    
    # Extract response
    assistant_message = response.choices[0].message
    tool_calls_metadata = []
    
    # Handle tool calls if any
    if assistant_message.tool_calls:
        for tool_call in assistant_message.tool_calls:
            tool_name = tool_call.function.name
            tool_args = json.loads(tool_call.function.arguments)
            
            # CRITICAL: Inject user_id from token (NEVER trust user input)
            tool_args["user_id"] = str(user_id)
            
            # Execute tool
            try:
                if tool_name == "add_task":
                    result = mcp_tools.add_task(
                        session, 
                        UUID(tool_args["user_id"]), 
                        tool_args["title"],
                        tool_args.get("description"),
                        tool_args.get("priority", "medium"),
                        tool_args.get("due_date"),
                        tool_args.get("is_recurring", False),
                        tool_args.get("recurrence_frequency", "daily")
                    )
                elif tool_name == "list_tasks":
                    result = mcp_tools.list_tasks(
                        session, 
                        UUID(tool_args["user_id"]), 
                        tool_args.get("status", "all")
                    )
                elif tool_name == "complete_task":
                    result = mcp_tools.complete_task(
                        session, 
                        UUID(tool_args["user_id"]), 
                        tool_args["task_id"]
                    )
                elif tool_name == "update_task":
                    result = mcp_tools.update_task(
                        session, 
                        UUID(tool_args["user_id"]), 
                        tool_args["task_id"],
                        tool_args.get("title"),
                        tool_args.get("description")
                    )
                elif tool_name == "delete_task":
                    result = mcp_tools.delete_task(
                        session, 
                        UUID(tool_args["user_id"]), 
                        tool_args["task_id"]
                    )
                else:
                    result = {"error": f"Unknown directive: {tool_name}"}
            except Exception as e:
                result = {"error": f"Execution Protocol Failed: {str(e)}"}
            
            # Record tool call
            tool_calls_metadata.append({
                "tool": tool_name,
                "arguments": {k: v for k, v in tool_args.items() if k != "user_id"},  # Don't expose user_id
                "result": result
            })
        
        # Get final response from assistant
        if assistant_message.content:
            response_text = assistant_message.content
        else:
            # Generate confirmation based on tool results
            response_text = _generate_confirmation(tool_calls_metadata)
    else:
        response_text = assistant_message.content if assistant_message.content else "Chief of Staff online. Awaiting signals."
    
    return {
        "response": response_text,
        "tool_calls": tool_calls_metadata
    }


def _generate_confirmation(tool_calls: List[Dict]) -> str:
    """Generate professional confirmation message from tool results."""
    if not tool_calls:
        return "Directive unclear. Please restate."
    
    last_call = tool_calls[-1]
    tool = last_call["tool"]
    result = last_call["result"]
    
    if "error" in result:
        return f"⚠️ {result['error']}"
    
    if tool == "add_task":
        return f"✅ Signal Captured: '{result['title']}' has been mapped to the graph."
    elif tool == "list_tasks":
        count = result["count"]
        if count == 0:
            return "Organizational Graph is empty. No active signals."
        tasks = result["tasks"]
        tasks_text = "\n".join([
            f"Signal #{t['id']}: {t['title']} {'✅' if t['completed'] else '⏳'}"
            for t in tasks
        ])
        return f"Organizational Scan Complete. {count} Active Signal(s):\n\n{tasks_text}\n\n💡 Reference signals by ID (e.g., 'Resolve Signal #{tasks[0]['id']}')."
    elif tool == "complete_task":
        return f"✅ Signal Resolved: '{result['title']}'."
    elif tool == "update_task":
        return f"✅ Graph Node Updated: '{result['title']}'."
    elif tool == "delete_task":
        return f"✅ Node Pruned: '{result['title']}' removed from graph."
    
    return "Directive Executed. ✅"
