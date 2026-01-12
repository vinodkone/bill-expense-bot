# Bill Expense Bot

CLI tool to download bills from carriers and submit to Expensify.

## Session Instructions
- At the start of each session, read @plan.md to understand current project status
- Keep plan.md updated as work progresses (mark tasks complete, add notes, update phases)

## Commands
- Activate venv: `source .venv/bin/activate`
- Download AT&T bill: `bill-bot download`
- View help: `bill-bot --help`

## Current Focus
Phase 3: Expensify Integration - see @plan.md for full roadmap.

## Architecture
- Playwright for browser automation with persistent Chrome session
- Manual login (user handles auth), automated navigation
- Bills saved to `./downloads/`

## Technical Notes
- Uses system Chrome to avoid bot detection
- Chrome path: `/Applications/Google Chrome 2.app/Contents/MacOS/Google Chrome`
- Bot detection bypass: `--disable-blink-features=AutomationControlled`
