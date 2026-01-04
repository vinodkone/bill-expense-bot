"""AT&T bill download automation."""

from pathlib import Path
from typing import Optional
from playwright.sync_api import sync_playwright


ATT_LOGIN_URL = "https://www.att.com/acctmgmt/login"
ATT_BILLING_URL = "https://www.att.com/acctmgmt/billandpay"


def download_att_bill(download_dir: Path) -> Optional[Path]:
    """
    Open AT&T, let user log in, then download the bill.

    Args:
        download_dir: Directory to save the downloaded bill

    Returns:
        Path to downloaded bill, or None if failed
    """
    download_dir.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        # Launch visible browser
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(accept_downloads=True)
        page = context.new_page()

        # Open login page
        print(f"\nOpening AT&T login page...")
        page.goto(ATT_LOGIN_URL)

        print("\n" + "="*50)
        print("Please log in to AT&T")
        print("Press ENTER here when you're logged in...")
        print("="*50 + "\n")
        input()

        # Navigate to billing
        print("Navigating to billing page...")
        page.goto(ATT_BILLING_URL)
        page.wait_for_load_state("networkidle")

        print("\n" + "="*50)
        print("Please navigate to your bill and click Download/View PDF")
        print("Press ENTER here when the download starts...")
        print("="*50 + "\n")

        # Wait for user to trigger download
        with page.expect_download(timeout=300000) as download_info:
            input()

        download = download_info.value
        save_path = download_dir / f"att_bill.pdf"
        download.save_as(save_path)

        print(f"Bill saved to: {save_path}")

        browser.close()
        return save_path
