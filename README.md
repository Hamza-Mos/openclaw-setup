# OpenClaw on Mac Mini - Setup Guide

How I set up a 24/7 personal AI assistant using [OpenClaw](https://github.com/openclaw/openclaw) on a Mac Mini. It monitors iMessage, WhatsApp, Gmail, Calendar, and Twitter — all controlled through Telegram.

## What's here

- **[setup.md](./setup.md)** — The complete setup guide. Everything from API keys to cron jobs to workspace files.
- **[blog-draft-openclaw-daily-driver.md](./blog-draft-openclaw-daily-driver.md)** — Blog post covering what it actually does day-to-day, what broke, and what I learned after a month.
- **[scripts/](./scripts/)** — Ready-to-use Python scripts for checking iMessages (via BlueBubbles) and WhatsApp messages (via wacli SQLite).

## Quick start

1. Read [setup.md](./setup.md) — it's self-contained
2. Set aside 1-2 hours for core setup + 15-30 min per optional integration
3. You only _need_ an Anthropic API key and a Telegram bot. Everything else is modular.

## What it connects to

| Channel                  | Tool                                         | Required?             |
| ------------------------ | -------------------------------------------- | --------------------- |
| Telegram                 | OpenClaw built-in                            | Yes (command channel) |
| iMessage                 | [BlueBubbles](https://bluebubbles.app)       | Optional              |
| WhatsApp                 | [wacli](https://github.com/steipete/wacli)   | Optional              |
| Gmail / Calendar / Drive | [gog](https://gogcli.sh/)                    | Optional              |
| Twitter/X                | [xurl](https://github.com/xdevplatform/xurl) | Optional              |
| Web search               | [Perplexity API](https://perplexity.ai)      | Optional              |

## Hardware

Mac Mini M4 (Apple Silicon, 16GB RAM, macOS Sequoia). Runs 24/7, accessed remotely via [Tailscale](https://tailscale.com).

## Cost

~$90-145/month without Twitter API, ~$120-195/month with it (pay-per-use). See the [setup guide](./setup.md) for details.
