# MCP Setup and Verification

**Status**: Partially configured (policy documented, workspace file missing before Sprint 7)
**Last updated**: March 20, 2026

---

## 1. What "configured" means in this repository

For this project, MCP is considered configured only when:

1. agent workflow policy exists in docs,
2. workspace has an explicit MCP server config file,
3. team can verify tool access in editor sessions.

Before Sprint 7, only item (1) existed.

---

## 2. Current Repository Status

- Policy and workflow: available in [LLM_AGENTS_GUIDE.md](LLM_AGENTS_GUIDE.md)
- Workspace MCP config: provided in `.vscode/mcp.json` (added in Sprint 7)
- Verification: requires opening VS Code MCP panel and checking server availability

---

## 3. Operational Notes

- MCP availability is environment-dependent (local VS Code + installed server binaries).
- This repository stores the expected server command and arguments, but cannot guarantee host-level installation.
- If command is missing, install the MCP server executable defined in `.vscode/mcp.json`.
