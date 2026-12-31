# Firefox-Kit Claude plugins

Plugin marketplace for Claude Code and Cowork, maintained by Firefox-Kit.

## Plugins

| Plugin | Version | Source |
|---|---|---|
| prompt-improver | 0.7.1 | [Firefox-Kit/claude-code-prompt-improver](https://github.com/Firefox-Kit/claude-code-prompt-improver), pinned to the v0.7.1 release commit |
| prompt-architect | 3.5.1 | [Firefox-Kit/prompt-architect](https://github.com/Firefox-Kit/prompt-architect), pinned to commit `6c7a2c7` on `main` |
| source-evidence-assessment | 0.2.0 | [Firefox-Kit/source-evidence-assessment](https://github.com/Firefox-Kit/source-evidence-assessment), pinned to the `source-evidence-assessment--v0.2.0` release commit |
| thorough-web-search | 1.1.0 | [Firefox-Kit/thorough-web-search](https://github.com/Firefox-Kit/thorough-web-search), pinned to commit `d25bffb` on `main` |
| discovery-to-launch | 1.0.0 | [Firefox-Kit/discovery-to-launch](https://github.com/Firefox-Kit/discovery-to-launch) (Korean), pinned to commit `9e523af` on `main` |

## Install

Add the marketplace once:

```bash
claude plugin marketplace add Firefox-Kit/claude-plugins
```

Then install the plugins you want:

```bash
claude plugin install prompt-improver@firefox-kit
claude plugin install prompt-architect@firefox-kit
claude plugin install source-evidence-assessment@firefox-kit
claude plugin install thorough-web-search@firefox-kit
claude plugin install discovery-to-launch@firefox-kit
```

These commands install on one machine only.
For Cowork, cloud sessions and Claude Code projects, add the marketplace `Firefox-Kit/claude-plugins` at [claude.ai/customize/plugins](https://claude.ai/customize/plugins) and install the plugins there.
`discovery-to-launch` works in projects, so it needs this route; see [its README](https://github.com/Firefox-Kit/discovery-to-launch#readme).

## Release policy

Each plugin entry pins a reviewed commit with a 40-character `sha`.
`ref` records the tag or branch that commit was taken from; installs use the `sha`, so later commits on that branch are not picked up until the entry is updated.
Changes to `.claude-plugin/marketplace.json` go through pull requests.
