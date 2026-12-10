"""Mở thư viện như người học, tua từng bài mới và làm câu vận dụng, sử dụng Chrome."""
import os
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
URL = (ROOT / "Bắt đầu học.html").as_uri()


def run(slugs):
    with sync_playwright() as pw:
        chrome = Path(os.environ["ProgramFiles"]) / "Google/Chrome/Application/chrome.exe"
        browser = pw.chromium.launch(executable_path=str(chrome))
        page = browser.new_page(viewport={"width":1280,"height":840})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("requestfailed", lambda req: errors.append(req.url) if req.resource_type in ["script","image","stylesheet"] else None)
        page.goto(URL)
        assert page.get_by_role("link",name="Video bài giải",exact=True).count() == 4
        page.locator(".section-head a[href='#films']").click()
        page.wait_for_selector("h1.page-title")
        films = page.evaluate("window.D23.films")
        assert page.locator("article.film-card").count() == len(films)
        if not slugs:
            slugs = page.evaluate("Object.keys(window.D23.filmChecks)")
        for i,slug in enumerate(slugs):
            entry = next(f for f in films if f["id"]==slug)
            page.set_viewport_size({"width":360 if i%2==0 else 1280,"height":820})
            page.locator(f"h3 a[href='#film/{slug}']").click()
            page.wait_for_selector("[data-seek]")
            page.wait_for_function("document.querySelector('video').readyState >= 2")
            measured=page.locator("video").evaluate("v=>v.duration")
            assert abs(measured-entry["duration"])<.09,(slug,measured)
            for name in (".mp4",".srt"):
                assert (ROOT/"Video D23"/(entry["file"]+name)).is_file()
            if entry.get("poster"):
                assert (ROOT/entry["poster"]).is_file()
            marks=page.locator("[data-seek]")
            assert marks.count()==len(entry["chapters"])
            for index in (1,marks.count()-1):
                t=float(marks.nth(index).get_attribute("data-seek"))
                marks.nth(index).click()
                page.wait_for_function("t=>{const v=document.querySelector('video');return !v.paused&&!v.seeking&&v.currentTime>=t&&v.currentTime<t+4}",arg=t)
            page.locator("video").evaluate("v=>v.pause()")
            check = page.evaluate("s=>window.D23.filmChecks[s]",slug)
            if check:
                page.locator("[data-pick]").nth((check[2]+1)%3).click()
                assert "bad" in page.locator("#film-result").get_attribute("class")
                page.locator("[data-pick]").nth(check[2]).click()
                assert page.locator("#film-result").inner_text().startswith("Đúng.")
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"), slug
            page.locator(".quick a[href='#films']").click()
            page.wait_for_selector("article.film-card")
            print(f"{slug}: {measured:.2f}s, {len(entry['chapters'])} chapters, playback/seek OK",flush=True)
        page.goto(URL+"#video/2")
        page.wait_for_selector("video")
        assert "Bai-giai-chuong-2" in page.locator("video").get_attribute("src")
        assert not errors,errors
        browser.close()


if __name__ == "__main__":
    run(sys.argv[1:])
