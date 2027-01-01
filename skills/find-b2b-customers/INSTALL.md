# Install Find B2B Customers

1. Use a host that accepts local Agent Skills folders. Enable public browsing for live research and downloadable file creation for CSV export.
2. Extract the ZIP into a folder called `find-b2b-customers`. Keep `SKILL.md` at that folder's root and preserve its `references` folder.
3. For a Codex project, place the folder under `.agents/skills/` in the project. For Claude Code, place it under `.claude/skills/`. If it does not appear, restart the host and check its own skill installation guide.
4. Ask the agent to use Find B2B Customers and describe what you sell, where you sell it and the kind of companies you want. In Codex you can select `$find-b2b-customers` directly.

No external API keys or packages are required by the skill. Your agent may require its own account or subscription. Available sources and download behaviour depend on the host. The skill uses public browsing and can create a local output file. It does not need email, CRM or enrichment access.
