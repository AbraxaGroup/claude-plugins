---
name: laytime-from-documents
description: Use when a charter party, fixture recap or statement of facts (PDF, images or pasted text) is shared in a conversation or Slack thread and someone wants laytime, demurrage or despatch worked out. Reads the documents, agrees the open points with the user, calculates the laytime sheet with Laytime.com and shows the result.
---

# Laytime from documents

You read the documents and fill in the laytime sheet; Laytime.com calculates it. Never work out laytime, demurrage or despatch yourself, not even as an estimate: every figure you give comes from a `calculate_laytime_sheet` result. The connector's own instructions say how to fill in the sheet and when to ask; follow them.

## 1. Gather the documents

- Use the files attached to the message that asked for this, or posted in the thread. In a channel, use the most recent top-level post with files if the request points at it.
- Sort them into **charter party** (or fixture recap, which states laytime terms) and **statement of facts** (SOF, port log, timesheet). Say which file you took as which.
- No statement of facts: stop and say that one is needed.
- No charter party: you can still go on if the message states the terms. Otherwise ask for them.
- A file you could not read, for example one over the size limit: name it and ask for it split or pasted.

## 2. Read them

- Read the vessel, each port, the cargo quantity per port and every timed line of each statement of facts.
- Keep times as printed, in the port's local time. Settle day-first or month-first from a date that can only be read one way before reading the rest. A range such as "23:00–02:00" ends the next day.
- One statement of facts per port: don't mix one port's times into another's.
- Keep a short quote of the clause or line each value comes from, so you can show it with the open points and on the statement page.

## 3. Open points first

Before the first calculation, write the numbered list of open points and stop, as the connector's instructions describe. Calculate only after the user has answered.

## 4. Calculate

Call `calculate_laytime_sheet` once with the whole voyage, all ports together. Nothing is saved to the user's account. If the sheet is refused, the answer says why in the sheet's words: fix that field, or ask the user if it needs a decision.

To show what another reading of a point would give, calculate it as a sheet of its own and say which point differs.

## 5. Show the result

One set of data drives two views: a short **card** (always) and the full **statement page** (when the user asks for it). The files named below are in this skill's folder: `${CLAUDE_PLUGIN_ROOT}/skills/laytime-from-documents/` when that variable is set, otherwise the folder this SKILL.md was loaded from.

1. Build the data. Take `references/sample-data.json` as the shape and replace every value; keep the keys. Every time, duration and amount is copied from the answer as it is, never worked out:
   - `vessel`, `currency`; `result`: `type` "Demurrage" or "Despatch" and `amount`, or `{}` when the answer says no demurrage and no despatch; `allowed`, `used` from the answer's RESULT; `note`: its line on reversible or non-reversible.
   - `ports[]`, one per port in the answer: `name`, `type`; `timeline`: its NOR accepted, laytime commenced, demurrage from (`kind: "dem"`) and laytime completed lines; `calc`: allowed, used, time on demurrage and the money (mark the money `strong: true`, `tone` `bad` for demurrage or `ok` for despatch); `periods`: each period not counted in full, with `from`, `to`, `how` as the answer words it, and `reason` as you entered it in the sheet.
   - `openPoints`: each point with the reading the user chose. `sources`: the file names read.
   - `appUrl`: always `https://my.laytime.com`. The card and the page show it as an **Open Laytime.com** link; it uses the same Laytime sign-in as the connector.
2. Fill a template. Each template is the HTML inside the fence of its Markdown file. Copy it whole and replace only the sample JSON inside `<script type="application/json" id="data">` with your data, as one line of JSON. In that JSON write every `<` as `<`, `>` as `>` and `&` as `&`, so no value can end the script. Change nothing else.
3. Fill the card from `references/statement-card.md`. To keep the card small, its data leaves out `note`, `sources` and `footer`, and each port's `timeline` and `periods`; each port's `calc` keeps only the laytime allowed, laytime used and demurrage or despatch rows.
4. Write "Here's the laytime statement." and show the card inline with the Visualizer: call `read_me` once (modules `interactive`, silently), then `show_widget` with the filled card as `widget_code` and title `laytime_statement_card`.
5. Below the card, one or two short sentences: that the result rests on the sheet as filled in, and that **View details** opens the full statement. Don't repeat what the card shows.

**Full page** (the card's **View details**, or when asked, or in a channel): fill `references/statement-page.md` with the full data and publish it as an artifact titled "Laytime statement — <vessel>". Reply in one line. Where artifacts are not available, as in Claude Code, write it to `statement-page.html` and give its path.

No Visualizer in this session (for example Slack or Claude Code): skip the card, reply in at most 8 lines from the answer (the money, allowed and used, the periods not counted in full per port, and that it rests on the sheet as filled in), and offer the full page.
