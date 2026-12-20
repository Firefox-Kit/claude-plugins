# Firefox-Kit Claude plugins

Plugin marketplace for Claude Code and Cowork, maintained by Firefox-Kit.

## Plugins

| Plugin | Version | Source |
|---|---|---|
| prompt-improver | 0.7.1 | [Firefox-Kit/claude-code-prompt-improver](https://github.com/Firefox-Kit/claude-code-prompt-improver), pinned to the v0.7.1 release commit |
| diogenes | 1.2.3-fk.2 | [Firefox-Kit/diogenes](https://github.com/Firefox-Kit/diogenes), pinned to commit `b178e59` on `develop` |
| prompt-architect | 3.5.1 | [Firefox-Kit/prompt-architect](https://github.com/Firefox-Kit/prompt-architect), pinned to commit `6c7a2c7` on `main` |
| source-evidence-assessment | 0.2.0 | [Firefox-Kit/source-evidence-assessment](https://github.com/Firefox-Kit/source-evidence-assessment), pinned to the `source-evidence-assessment--v0.2.0` release commit |
| thorough-web-search | 1.0.0 | [Firefox-Kit/thorough-web-search](https://github.com/Firefox-Kit/thorough-web-search), pinned to the `thorough-web-search--v1.0.0` release commit |

## Install

Add the marketplace once:

```bash
claude plugin marketplace add Firefox-Kit/claude-plugins
```

Then install the plugins you want:

```bash
claude plugin install prompt-improver@firefox-kit
claude plugin install diogenes@firefox-kit
claude plugin install prompt-architect@firefox-kit
claude plugin install source-evidence-assessment@firefox-kit
claude plugin install thorough-web-search@firefox-kit
```

## Release policy

Each plugin entry pins a reviewed commit with a 40-character `sha`.
`ref` records the tag or branch that commit was taken from; installs use the `sha`, so later commits on that branch are not picked up until the entry is updated.
Changes to `.claude-plugin/marketplace.json` go through pull requests.
