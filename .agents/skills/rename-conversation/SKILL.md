---
name: rename-conversation
description: Rename the current conversation when the user asks to change its title, using the title management capability for the active harness.
---

# Rename a Conversation

When the user asks to rename the current conversation, set its title to the requested text. If the user gives no exact wording, choose a concise title that reflects the conversation.

First identify the active harness and use its conversation or thread title management tool. Under the Codex harness, use `mcp__codex_tui__set_thread_title`. That tool is Codex-specific; it is not a general conversation-renaming API. When another harness is active, use the tool or interface that best suits that harness and is available in the current environment. Do not call the Codex-specific tool for another harness.

After the rename action, confirm the title change only when the tool or interface reports success. If no suitable rename capability is available, tell the user that the title could not be changed through the current harness.
