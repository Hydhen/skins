# Use cases

Each file in `examples/` is a full screen. Names and figures in them are sample data.

| Need | Example | Configuration | Decisions worth copying |
|---|---|---|---|
| Directory with details and a chart of relations | `UsePeople.html` | dark, sky, default | The table is the largest panel. Details are cards in a second panel. The glowing line leads to the selected person |
| Queue of pull or merge requests from several sources | `UseReviews.html` | dark, sky, compact | State before source. A late source is named, with its time and a retry. The detail panel answers "can I approve this?" without leaving |
| Heavy settings | `UseAdmin.html` | light, violet, comfortable | One `.ui-formrow` per setting. Search across all settings. "Changed from default" is a badge. Unsaved changes collect in one bar that says why Save is off |
| Secrets and sensitive actions | `UseVault.html` | dark, amber, default | Hidden by default; reveal and copy are separate. Rotate is primary, Revoke is danger and asks for the name. The access log sits beside the value |
| Team and AI agents | `UseAgents.html` | dark, violet, strong | Agents have square avatars and a tag. Steps fold under a result. Production changes wait in an approval card. Permissions and Stop stay visible |
| Tickets with a timer and a dialog | `UseTickets.html` | light, sky, default | Segmented control for views, state on each row, status and child progress as cards, dialog over a scrim |

Not drawn, but the system covers them with the same parts: kanban (panel per column, card per ticket), log viewer (`.ui-code` in a panel), onboarding (`.ui-steps` above one panel). Charts are not covered: use a chart palette of your own and keep axes in `--ui-dim`.
