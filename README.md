# Portfolio UI Test Automation

![UI Tests](https://github.com/saksham-gif/portfolio-ui-tests/actions/workflows/main.yml/badge.svg)

Automated end-to-end web UI tests for my portfolio site, **[saksham-gif.github.io](https://saksham-gif.github.io/)**, built with **Python, Playwright and pytest** and run automatically through a **GitHub Actions CI pipeline**.

## Why I built it

My portfolio is a live web app with interactive project pop-ups. Every time I edit it, something can quietly break: a project stops opening, a nav link points nowhere, or the layout overflows on a phone. This suite catches those regressions automatically, on every push and every Monday, before a recruiter ever sees a broken page.

## What it tests

| Area | Test | What it checks |
|---|---|---|
| Page load | `test_page_loads_with_correct_title` | Site loads and the title is correct |
| Navigation | `test_nav_shows_name_and_section_links` | Name and About / Work / Craft / Journey / Contact links are visible |
| Navigation | `test_nav_links_point_to_existing_sections` | Every nav anchor targets a section that exists |
| Navigation | `test_clicking_work_link_scrolls_to_work` | Clicking "Work" updates the URL and scrolls the section into view |
| Projects | `test_projects_are_present` | Featured and "Further work" projects exist and every one has a title |
| Projects | `test_project_opens_and_closes` | Click opens the pop-up with the right project; the close button hides it |
| Projects | `test_escape_key_closes_project` | Pressing Escape closes the pop-up |
| Projects | `test_every_project_has_skill_tags` | Every project opens and lists its skill tags |
| Contact | `test_contact_links_are_valid` | Email (`mailto:`) and LinkedIn links are present and well-formed |
| Responsive | `test_mobile_layout_has_no_horizontal_scroll` | No sideways scrolling at phone width (390 px) |
| Responsive | `test_projects_open_on_mobile` | Projects still open on a phone-sized viewport |

**11 tests.** I verified they catch real bugs: removing the line that opens the project pop-up from the site's JavaScript makes 4 of them fail.

## How it's built

```
portfolio-ui-tests/
├── .github/workflows/main.yml   # CI pipeline: runs on push, PR, weekly and on demand
├── conftest.py                  # Playwright browser + desktop/mobile page fixtures
├── test_portfolio.py            # the 11 UI tests
├── pytest.ini
└── requirements.txt
```

- **Playwright (Python)** drives a real headless Chromium browser and uses auto-waiting `expect` assertions, so there are no fixed sleeps or flaky timing.
- **pytest fixtures** give every test a fresh browser context, at a desktop (1280×800) or a phone (390×844) viewport.
- **`BASE_URL`** is an environment variable, so the same suite can test the live site or a local copy before deploying.
- **GitHub Actions** installs Python and Chromium, runs the suite, and uploads a JUnit XML report as a build artifact.

## Run it locally

```bash
pip install -r requirements.txt
python -m playwright install chromium
pytest                                         # tests the live site
BASE_URL=http://localhost:8000/ pytest         # tests a local copy
```

## Next steps

- Visual regression screenshots with Playwright's `to_have_screenshot`
- A link checker that verifies every external link returns HTTP 200
- Run the suite against each pull request's preview before it merges to the live site

---
Built by **Saksham Sharma**, Mechatronics Engineering, Humber Polytechnic · [LinkedIn](https://www.linkedin.com/in/saksham-sharma-4862092b2)
