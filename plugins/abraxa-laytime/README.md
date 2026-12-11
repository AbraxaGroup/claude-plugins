# abraxa-laytime

Laytime, demurrage and despatch from a charter party and statements of facts:

| Skill | Use |
|---|---|
| `laytime-from-documents` | Read a charter party and the statements of facts, agree the open points with the user, calculate the laytime sheet with Laytime.com and show the result |

Claude reads the documents and fills in the laytime sheet; the user decides every open point. Every figure comes from Laytime.com, through the connector. Nothing is stored.

## The connector

The skill calls the **Laytime.com** connector's `calculate_laytime_sheet` tool. The connector is set up separately:

**Address:** `https://my.laytime.com/digital-hub/mcp`. Everyone signs in with their own Laytime account (Auth0 at `auth.laytime.com`).

- **claude.ai, Desktop and Cowork:** an Owner adds it once under *Organization settings → Connectors → Add → Custom*. Use that address and, under *Advanced settings → Use your own OAuth client*, the client id of the "Claude" Auth0 application. Laytime's Auth0 doesn't let Claude register itself, so this step can't be skipped. Each person then connects it under *Customize → Connectors* and signs in.
- **Claude Code:** the plugin brings the connector with it (`.mcp.json`). After installing, run `/mcp`, pick `plugin:abraxa-laytime:laytime` and sign in.
