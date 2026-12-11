# Abraxa Laytime for Claude

Work out laytime, demurrage and despatch from your voyage documents, with every figure calculated by [Laytime.com](https://my.laytime.com).

Share a charter party (or fixture recap) and the statements of facts in a conversation, and ask Claude for the laytime. Claude reads the documents, fills in the laytime sheet and lists the points that need a decision, such as how to count shifting or whether a notice of readiness was valid. You decide each point. Claude then sends the sheet to Laytime.com, which calculates it, and shows you the result: demurrage or despatch, laytime allowed and used, and per port the timeline and the periods that were not counted in full.

Claude never calculates laytime itself, not even as an estimate. Every time, duration and amount comes from the Laytime.com answer.

## What's included

| Component | What it does |
| --- | --- |
| `laytime-from-documents` skill | Reads the charter party and statements of facts, agrees the open points with you, calculates the voyage with Laytime.com and shows the result as a short card, with a full statement page on request. |
| Laytime.com connector | The remote MCP server at `https://my.laytime.com/digital-hub/mcp`, whose `calculate_laytime_sheet` tool calculates the sheet. |

Example prompts:

- "Work out demurrage for this voyage" (with the charter party and SOFs attached)
- "What would the result be if shifting counted in full?"
- "Show me the full laytime statement"

## Requirements

- A Laytime.com account. You sign in with it the first time you use the connector, and each person signs in with their own account.
- In Claude Code, the plugin brings the connector with it. Install it with `/plugin install abraxa-laytime --marketplace AbraxaGroup/claude-plugins`, then run `/mcp`, pick `plugin:abraxa-laytime:laytime` and sign in.

## Data and privacy

- Claude reads your documents itself. The documents are not sent to Laytime.com: only the laytime sheet Claude fills in from them (vessel, ports, cargo quantities, laytime terms and the timed events) is sent to the connector above.
- The plugin sends data to no other service. The result card and statement page load nothing from other sites.
- Nothing is saved to your Laytime.com account: each calculation is run, returned and deleted straight away. Laytime.com's database backups keep a copy for up to 14 days.
- Laytime.com [privacy policy](https://laytime.com/privacy.html) and [terms](https://laytime.com/terms.html)

## Limitations

- The result rests on the sheet as filled in. Check the open points and the quoted clauses before relying on a figure.
- Times are read as printed in each statement of facts, in the port's local time.
- If no statement of facts is shared, Claude asks for one before calculating.

## Support

- Documentation: [Laytime.com for Claude](https://github.com/AbraxaGroup/claude-plugins/blob/main/docs/laytime-for-claude.md)
- Contact: [contact@laytime.com](mailto:contact@laytime.com)
- Security: to report a vulnerability, write to [contact@laytime.com](mailto:contact@laytime.com) with "Security" in the subject line.

## License

MIT. See the `LICENSE` file.
