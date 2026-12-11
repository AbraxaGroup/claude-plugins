# Abraxa Claude plugins

A Claude plugin marketplace.

| Plugin | What it does |
|---|---|
| [abraxa-laytime](plugins/abraxa-laytime) | Laytime, demurrage and despatch from a charter party and statements of facts, calculated by Laytime.com |

Documentation: [Laytime.com for Claude](docs/laytime-for-claude.md)

## Install

**Claude Code**

```
/plugin marketplace add AbraxaGroup/claude-plugins
/plugin install abraxa-laytime@abraxa
```

**claude.ai (Team or Enterprise):** an Owner syncs this repository under *Organization settings → Plugins & skills → Add*, then sets who gets each plugin.

Plugins that call a service need its connector set up separately. Each plugin's README says how.
