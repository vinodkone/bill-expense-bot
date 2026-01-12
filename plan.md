# Bill Expense Bot - Implementation Plan

## Overview
CLI tool to automatically download bills from AT&T/Verizon and submit to Expensify.

## Approach
End-to-end with one provider first (AT&T), then add more carriers.

---

## Phase 1: Project Setup ✅
- [x] Initialize Python project with pyproject.toml
- [x] Add Typer CLI framework
- [x] Create basic CLI commands: `download`, `submit`, `run`

## Phase 2: AT&T Bill Download ✅
- [x] Add Playwright for browser automation
- [x] Use system Chrome to avoid bot detection
- [x] Open AT&T, user logs in manually
- [x] Navigate to billing page (click Account → Billing)
- [x] Find and click "Download PDF" → "Regular PDF"
- [x] Capture download event and save to ./downloads/

### Solved Issues
1. Direct billing URL gets blocked → Click through menu instead
2. PDF opens as blob: URL → Use `expect_download()` to capture
3. "Billing" link selector → Try multiple selectors

### AT&T Site Structure (discovered)
- Login redirects to: `att.com/acctmgmt/overview`
- Billing page: `att.com/acctmgmt/billing/mybillingcenter`
- Download PDF is a dropdown → "Regular PDF" option
- PDF opens as blob: URL in new tab

## Phase 3: Expensify Integration ⏳
- [ ] Open Expensify, user logs in manually
- [ ] Create expense report for the month
- [ ] Upload PDF bills
- [ ] Let SmartScan extract details

## Phase 4: Full Workflow ⏳
- [ ] Wire up `bill-bot run` command
- [ ] Download AT&T → Submit to Expensify

## Phase 5: Verizon Bill Download ⏳
- [ ] Similar flow to AT&T
- [ ] Discover Verizon site structure
- [ ] Add carrier selection back to CLI

---

## Technical Notes

### Chrome Path
```
/Applications/Google Chrome 2.app/Contents/MacOS/Google Chrome
```

### Bot Detection Bypass
```python
p.chromium.launch_persistent_context(
    args=["--disable-blink-features=AutomationControlled"],
)
```

### Blob URL PDF Extraction
```javascript
const response = await fetch(document.location.href);
const blob = await response.blob();
const reader = new FileReader();
reader.readAsDataURL(blob);
// Then base64 decode in Python
```

---

## Commands
```bash
# Activate venv
cd /Users/vinod/workspace/bill-expense-bot
source .venv/bin/activate

# Test AT&T download
bill-bot download att

# View help
bill-bot --help
```
