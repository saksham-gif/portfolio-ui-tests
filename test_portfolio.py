"""End-to-end UI tests for saksham-gif.github.io.

Covers page load, navigation, the project entries and their
pop-up details, contact links and the mobile layout.
"""
import re

from playwright.sync_api import expect

SECTIONS = ["About", "Work", "Craft", "Journey", "Contact"]

# Every control that opens a project: the buttons on the large featured
# projects, plus the rows in the "Further work" list.
PROJECT_OPENERS = "#featured .feature .text-link, #indexList .i-row"


# ---------- Page load ----------

def test_page_loads_with_correct_title(page):
    expect(page).to_have_title(re.compile("Saksham Sharma"))


def test_nav_shows_name_and_section_links(page):
    expect(page.locator("#nav .wordmark")).to_have_text("Saksham Sharma")
    for section in SECTIONS:
        expect(page.locator(".nav-links a", has_text=section)).to_be_visible()


# ---------- Navigation ----------

def test_nav_links_point_to_existing_sections(page):
    links = page.locator(".nav-links a")
    expect(links).to_have_count(len(SECTIONS))
    for i in range(links.count()):
        target = links.nth(i).get_attribute("href")  # e.g. "#work"
        assert target.startswith("#"), f"Unexpected nav link: {target}"
        expect(page.locator(target)).to_have_count(1)


def test_clicking_work_link_scrolls_to_work(page):
    page.locator(".nav-links a", has_text="Work").click()
    expect(page).to_have_url(re.compile("#work$"))
    expect(page.locator("#work")).to_be_in_viewport()


# ---------- Projects ----------

def test_projects_are_present(page):
    for entries, title in [("#featured .feature", ".f-title"), ("#indexList .i-row", ".i-title")]:
        items = page.locator(entries)
        assert items.count() >= 1, f"No projects found in {entries}"
        for i in range(items.count()):
            expect(items.nth(i).locator(title)).not_to_be_empty()


def test_project_opens_and_closes(page):
    project = page.locator("#featured .feature").first
    title = project.locator(".f-title").text_content()
    modal = page.locator("#modal")

    expect(modal).to_be_hidden()
    project.locator(".text-link").click()
    expect(modal).to_be_visible()
    expect(page.locator("#mTitle")).to_have_text(title)
    expect(page.locator("#mBody")).not_to_be_empty()

    page.locator("#mClose").click()
    expect(modal).to_be_hidden()


def test_escape_key_closes_project(page):
    page.locator("#indexList .i-row").first.click()
    expect(page.locator("#modal")).to_be_visible()
    page.keyboard.press("Escape")
    expect(page.locator("#modal")).to_be_hidden()


def test_every_project_has_skill_tags(page):
    openers = page.locator(PROJECT_OPENERS)
    assert openers.count() >= 1, "No projects found"
    for i in range(openers.count()):
        openers.nth(i).click()
        expect(page.locator("#modal")).to_be_visible()
        title = page.locator("#mTitle").text_content()
        assert page.locator("#mTags .tag").count() > 0, f"{title} has no tags"
        page.locator("#mClose").click()
        expect(page.locator("#modal")).to_be_hidden()


# ---------- Contact ----------

def test_contact_links_are_valid(page):
    contact = page.locator("#contact")
    expect(contact.locator("a[href^='mailto:']")).to_have_count(1)
    linkedin = contact.locator("a", has_text="LinkedIn")
    expect(linkedin).to_have_attribute("href", re.compile(r"linkedin\.com/in/"))


# ---------- Responsive layout ----------

def test_mobile_layout_has_no_horizontal_scroll(mobile_page):
    overflow = mobile_page.evaluate(
        "document.documentElement.scrollWidth - document.documentElement.clientWidth"
    )
    assert overflow <= 1, f"Page scrolls sideways on mobile by {overflow}px"


def test_projects_open_on_mobile(mobile_page):
    mobile_page.locator("#featured .feature .text-link").first.click()
    expect(mobile_page.locator("#modal")).to_be_visible()
    expect(mobile_page.locator("#mTitle")).not_to_be_empty()
