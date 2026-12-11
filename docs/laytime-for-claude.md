# Laytime.com for Claude

## What it does

Laytime.com for Claude works out laytime, demurrage and despatch from your voyage documents. Share a charter party (or fixture recap) and the statements of facts in a conversation with Claude, and ask for the laytime.

Claude reads the documents, fills in the laytime sheet and agrees the open points with you. Laytime.com then calculates the sheet. Claude never calculates laytime itself, not even as an estimate: every time, duration and amount comes from Laytime.com.

It comes in two parts that work together:

- **The Laytime.com connector** links Claude to Laytime.com, which does the calculation.
- **The Abraxa Laytime plugin** teaches Claude how to read the documents, ask about open points and present the result.

## Requirements

- A Laytime.com account. Each person signs in with their own account. To get one, contact <contact@laytime.com>.
- Claude on the web, desktop or mobile, or Claude Code.

## Connecting

You connect once, then sign in with your Laytime.com account.

**In Claude (web, desktop, mobile)**

1. Open **Customize** and find **Laytime.com** in the connector directory.
2. Select **Connect** and sign in with your Laytime.com account.
3. Under **Plugins**, add **Abraxa Laytime**.

On a Team or Enterprise plan, an Owner may first need to allow the connector and the plugin for your organization.

**In Claude Code**

1. Install the **abraxa-laytime** plugin. It brings the connector with it.
2. Run `/mcp`, pick `plugin:abraxa-laytime:laytime` and sign in.

## Using it

1. **Share the documents.** Attach the charter party (or fixture recap) and one statement of facts per port, as PDFs, images or pasted text. Claude says which file it took as which.
2. **Answer the open points.** Before calculating, Claude lists the points that need a decision, with the clause or SOF line each comes from. For example: does shifting count in full or at half, or is a notice of readiness valid from tender or from free pratique. You decide each one.
3. **Get the result.** Claude sends the whole voyage to Laytime.com and shows a short card: demurrage or despatch, laytime allowed and used, and the figures per port.
4. **Open the full statement.** Select **View details** on the card for the timeline per port, the periods not counted in full and the open points as you decided them.

To see what another reading of a clause would give, ask for it. Claude calculates it as a separate sheet and says which point differs.

Example prompts:

- "Work out demurrage for this voyage" (with the charter party and SOFs attached)
- "What would the result be if shifting counted in full?"
- "Show me the full laytime statement"

## Data and privacy

Your documents stay in Claude. Only the laytime sheet Claude fills in from them is sent to Laytime.com: vessel, ports, cargo quantities, laytime terms and the timed events.

- **Nothing is saved to your account.** Each calculation is run, returned and deleted straight away. Laytime.com's database backups keep a copy for up to 14 days.
- **No other services.** The plugin sends data only to Laytime.com. The result card and statement page load nothing from other sites.
- **Your own access.** Each person signs in with their own Laytime.com account, and Claude acts only with that person's access.

See the Laytime.com [privacy policy](https://laytime.com/privacy.html) and [terms](https://laytime.com/terms.html).

## Troubleshooting

| Problem | What to do |
| --- | --- |
| Sign-in to Laytime.com fails | Check that you can sign in at [my.laytime.com](https://my.laytime.com) with the same account. Then disconnect and reconnect the connector. |
| Claude says the connector is not available | Check that the Laytime.com connector is connected and turned on for this conversation. On Team or Enterprise, ask an Owner whether it is allowed for your organization. |
| Claude asks for a statement of facts | A calculation needs at least one statement of facts. Attach one per port. |
| A file could not be read | It may be over the size limit or a poor scan. Split it, or paste the text. |
| Laytime.com refuses the sheet | The answer names the field. Give Claude the missing term, or correct the value it shows. |
| The result looks wrong | Check the open points and the quoted clauses. The result rests on the sheet as filled in. Ask Claude to recalculate with another reading. |

## Support

For help with your account, the connector or a calculation, write to <contact@laytime.com>.

To report a security vulnerability, write to the same address with "Security" in the subject line.
