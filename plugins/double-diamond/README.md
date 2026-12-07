# Double Diamond (Claude Code plugin)

Guides software work from an initial request to a validated implementation using the Design Council's
Double Diamond: **Discover → Define → Develop → Deliver**. One orchestrator owns the work and a shared work
brief; optional non-editing specialists (`dd-researcher`, `dd-solution-architect`, `dd-reviewer`) and an
optional scoped `dd-implementer` can be delegated self-contained tasks.

## Install

```text
/plugin marketplace add PeterMilovcik/DoubleDiamond
/plugin install double-diamond@double-diamond-marketplace
```

## Use

Run `/double-diamond:double-diamond`, or ask Claude to "use the Double Diamond process" for a task.
Add "Use Full effort" for ambiguous or architectural work. No further setup is needed.

For Standard and Full work the agent stops at three gates (Problem agreed, Solution chosen, Outcome checked),
agrees a validation contract with you before building, and keeps a work brief with an event log in
`.agent-work/<work-item>/`.

## License

Copyright 2026 Peter Miľovčík. [PolyForm Shield 1.0.0](LICENSE): free for any use that does not compete with
this software. Competing products need a commercial license; see
[COMMERCIAL-LICENSE.md](https://github.com/PeterMilovcik/DoubleDiamond/blob/main/COMMERCIAL-LICENSE.md).

The Double Diamond is the work of the [Design Council](https://www.designcouncil.org.uk/resources/the-double-diamond/),
licensed under CC BY 4.0. This plugin adapts it and is not affiliated with or endorsed by the Design Council.
