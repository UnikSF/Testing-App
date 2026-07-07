# Cookbook = model download + serve flow in the real Odysseus workspace.
# Download puts files on disk; Serve launches a backend (Ollama / llama.cpp)
# and registers a ModelEndpoint so the model appears in the chat picker.
from playwright.sync_api import Page
from .base_page import BasePage


class CookbookPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.download_buttons = page.get_by_role("button", name="Download")
        self.serve_buttons = page.get_by_role("button", name="Serve")
        self.ollama_models = page.locator("[data-ollama='true'], [data-testid='ollama-model']")

    def navigate(self):
        self.page.get_by_role("link", name="Cookbook").or_(
            self.page.get_by_role("link", name="Models")
        ).click()
        self.page.wait_for_load_state("networkidle")

    def get_listed_model_count(self) -> int:
        return self.page.locator("[data-testid='model-card'], .model-card, .model-item").count()

    def serve_first_ollama_model(self):
        serve = self.serve_buttons.first
        assert serve.is_visible(), "No Serve button visible — is Ollama running?"
        serve.click()
        self.page.wait_for_load_state("networkidle")
