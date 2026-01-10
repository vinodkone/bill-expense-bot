"""AT&T bill download automation."""

import base64
import time
from pathlib import Path
from typing import Optional
from playwright.sync_api import sync_playwright


ATT_HOME_URL = "https://www.att.com/"
ATT_BILLING_URL = "https://www.att.com/acctmgmt/billandpay"


def download_att_bill(download_dir: Path) -> Optional[Path]:
    """
    Open AT&T, let user log in, then automatically download the bill.
    """
    download_dir.mkdir(parents=True, exist_ok=True)
    save_path = download_dir / "att_bill.pdf"

    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir="",
            headless=False,
            executable_path="/Applications/Google Chrome 2.app/Contents/MacOS/Google Chrome",
            accept_downloads=True,
            viewport={"width": 1280, "height": 800},
            args=["--disable-blink-features=AutomationControlled"],
        )
        page = context.new_page()

        # Step 1: Open billing URL - will redirect to login
        print("\nOpening AT&T billing page...")
        page.goto(ATT_BILLING_URL, wait_until="domcontentloaded", timeout=30000)

        print("\n" + "="*50)
        print("Please log in to AT&T")
        print("Press ENTER once you're logged in...")
        print("="*50 + "\n")
        input()

        # Step 2: Navigate to billing by clicking through menu
        print("Navigating to billing page...")

        # Click Account
        try:
            page.locator("text=Account").first.click(timeout=3000)
            time.sleep(1)
        except:
            pass

        # Click Billing - try multiple selectors
        for sel in ["text=Billing", "text=Bill", "a[href*='billing']", "a[href*='billandpay']", "text=View bill"]:
            try:
                link = page.locator(sel).first
                if link.is_visible(timeout=1000):
                    print(f"Clicking: {sel}")
                    link.click()
                    time.sleep(2)
                    break
            except:
                continue

        print(f"Current URL: {page.url}")

        # Step 3: Click Download PDF dropdown, then Regular PDF
        print("Looking for Download PDF...")
        downloaded = False

        try:
            download_btn = page.locator("text=Download PDF").first
            if download_btn.is_visible(timeout=2000):
                print("Clicking Download PDF dropdown...")
                download_btn.click()
                time.sleep(1)

                regular_pdf = page.locator("text=Regular PDF").first
                if regular_pdf.is_visible(timeout=2000):
                    print("Clicking Regular PDF...")

                    # Listen for download event
                    with page.expect_download(timeout=30000) as download_info:
                        regular_pdf.click()

                    download = download_info.value
                    print(f"Download started: {download.suggested_filename}")
                    download.save_as(save_path)
                    print(f"Bill saved to: {save_path}")
                    downloaded = True
        except Exception as e:
            print(f"Download failed: {e}")

        # Fallback: let user do it manually
        if not downloaded:
            print("\n" + "="*50)
            print("Could not download automatically.")
            print("Please click Download PDF > Regular PDF manually.")
            print("Press ENTER after the PDF opens in a new tab...")
            print("="*50 + "\n")
            input()
            downloaded = save_pdf_from_tabs(context, page, save_path)

        if not downloaded:
            print("Could not save PDF. Please download manually.")

        context.close()
        return save_path if downloaded else None


def save_pdf_from_tabs(context, main_page, save_path: Path) -> bool:
    """Check all tabs for a PDF and save it."""
    for p in context.pages:
        if p != main_page:
            pdf_url = p.url.lower()
            if ".pdf" in pdf_url or pdf_url.startswith("blob:"):
                print(f"PDF tab found: {p.url[:60]}...")

                try:
                    if pdf_url.startswith("blob:"):
                        print("Extracting PDF from blob...")
                        pdf_data = p.evaluate("""async () => {
                            const response = await fetch(document.location.href);
                            const blob = await response.blob();
                            const reader = new FileReader();
                            return new Promise((resolve) => {
                                reader.onloadend = () => resolve(reader.result.split(',')[1]);
                                reader.readAsDataURL(blob);
                            });
                        }""")
                        with open(save_path, "wb") as f:
                            f.write(base64.b64decode(pdf_data))
                    else:
                        response = p.request.get(p.url)
                        with open(save_path, "wb") as f:
                            f.write(response.body())

                    print(f"Bill saved to: {save_path}")
                    p.close()
                    return True
                except Exception as e:
                    print(f"Failed to save PDF: {e}")

    return False
