from playwright.sync_api import Page
from .base_page import BasePage


class SettingsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.connect_bank_btn = page.get_by_role("button", name="Connect bank")
        self.sync_btn = page.get_by_role("button", name="Sync")
        self.sync_success_msg = page.get_by_text("Sync complete", exact=False)
        self.sync_error_msg = page.locator("[data-testid='sync-error'], [role='alert']")

    def trigger_bank_connection(self):
        self.connect_bank_btn.click()

    def trigger_sync(self):
        self.sync_btn.click()
        self.page.wait_for_load_state("networkidle")

    def sync_succeeded(self) -> bool:
        return self.is_visible(self.sync_success_msg, timeout=10000)

    def has_sync_error(self) -> bool:
        return self.is_visible(self.sync_error_msg, timeout=5000)
