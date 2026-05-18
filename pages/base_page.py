from core.base_page import BasePage
from playwright.sync_api import Page


class PageBase(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.page = page

    def navigate_to(self, url: str):
        if url.startswith('http'):
            self.page.goto(url)
        elif url.startswith('file://'):
            self.page.goto(url)
        else:
            from config.config import config
            base = config.base_url
            if base.startswith('file://'):
                self.page.goto(f"{base}/{url}")
            else:
                self.page.goto(f"{base}{url}" if url.startswith('/') else f"{base}/{url}")

    def wait_page_loaded(self, timeout: float = 30):
        self.page.wait_for_load_state('domcontentloaded', timeout=timeout * 1000)
        self.page.wait_for_load_state('load', timeout=timeout * 1000)

    def get_current_url(self) -> str:
        return self.page.url

    def refresh(self):
        self.page.reload()

    def get_page_title(self) -> str:
        return self.page.title()
