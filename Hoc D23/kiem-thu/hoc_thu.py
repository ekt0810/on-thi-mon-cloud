"""Học thử bằng Chrome trong profile tạm; không truy cập hồ sơ thật của sinh viên."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[2]
URL=(ROOT/"Bắt đầu học.html").as_uri()
IDS=["1.1","1.2","1.3","1.4","1.5","2.1","2.2","2.3","2.4","2.5","3.1","3.2","3.3","4.1","4.2","4.3","4.4"]
PRACTICE=dict(zip(IDS,[1,2,1,2,0,1,1,2,1,0,1,2,0,1,2,1,0]))
EXAM=dict(zip(IDS,[0,1,0,1,2,2,0,0,2,1,2,0,1,2,0,2,1]))


EXAM_B=dict(zip(IDS,[0,1,2,1,0,2,1,2,0,1,2,0,1,2,0,1,2]))


def run():
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=str(Path(os.environ["ProgramFiles"])/"Google/Chrome/Application/chrome.exe"),headless=True)
        ctx=browser.new_context(viewport={"width":1320,"height":860})
        errors=[]; requests=[]
        ctx.on("request",lambda r:requests.append(r.url))
        page=ctx.new_page()
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.goto(URL);page.wait_for_selector("video")
        def nav(fragment):
            page.evaluate("(s)=>location.hash=s",fragment)
            page.wait_for_function("s=>location.hash==='#'+s",arg=fragment)
            page.evaluate("()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
        def click(action):page.locator('[data-action="'+action+'"]').click()
        def answer(action,k):page.locator(f'[data-action="{action}"][data-value="{k}"]').click()
        def text(selector):return page.locator(selector).inner_text()
        def media():
            page.wait_for_function("()=>document.querySelector('video')?.readyState>=2")
            duration=page.locator("video").evaluate("v=>v.duration")
            assert duration>30 and page.locator("video").evaluate("v=>v.videoWidth")>=1280
            page.locator("video").evaluate("async v=>{v.muted=true; await v.play()}")
            page.wait_for_function("()=>document.querySelector('video').currentTime>0.15")
            page.locator("video").evaluate("v=>{v.pause();v.currentTime=v.duration-2}")
            page.wait_for_function("()=>!document.querySelector('video').seeking")
            assert not page.locator("video").evaluate("v=>Boolean(v.error)")
            return duration
        durations=[media()]
        assert len(page.get_by_role("link",name="Video bài giải",exact=True).all())==4
        for ch in range(1,5):
            nav("video/"+str(ch));durations.append(media())
        print("Played and sought through 5 local videos",durations,flush=True)
        for id in IDS:
            nav("learn/"+id)
            assert text(".lesson h1") and page.locator(".source a").count()>=2
            for href in page.locator(".source a[target]").evaluate_all("a=>a.map(n=>decodeURIComponent(n.getAttribute('href').split('#')[0]))"):
                assert (ROOT/href).is_file(),href
            answer("practice",(PRACTICE[id]+1)%3)
            assert "Đáp án đúng" in text("#feedback")
            if id==IDS[0]:
                nav("review"); assert page.locator('[href="#learn/1.1"]').count()>0
                nav("learn/1.1")
            else:click("retry")
            answer("practice",PRACTICE[id]);assert text("#feedback").startswith("Đúng.")
        nav("home")
        progress=page.get_by_text("17/17 mục đã trả lời đúng khi luyện",exact=True)
        assert progress.is_visible()
        page.reload();progress.wait_for()
        print("17 practice questions: wrong answer, rationale, retry, saved progress and 17/17",flush=True)

        for i,(field,wrong,right) in enumerate([("nodes","0","4"),("bw","0","80"),("gap","0","15"),("cores","0","4")],1):
            nav("lab/"+str(i));click("lab-check");assert "Đạt thử thách" not in text("#lab-feedback")
            box=page.locator(f'[data-field="{field}"]');box.fill(wrong);assert "Nhập số nguyên" in text("#lab-result")
            box.fill(right);click("lab-check");assert text("#lab-feedback").startswith("Đạt thử thách")
        for ch in range(1,5):
            nav("essay/"+str(ch))
            page.locator("#essay").fill("Bài viết thử riêng "+str(ch))
            page.locator("#rubric summary").click();page.locator("[data-check]").nth(1).check()
            page.reload();assert page.locator("#essay").input_value()=="Bài viết thử riêng "+str(ch)
            page.locator("#rubric summary").click();assert page.locator("[data-check]").nth(1).is_checked()
        nav("lab/1");page.get_by_role("link",name="Kiểm tra toàn vẹn").click()
        page.wait_for_selector("#sample")
        assert page.locator("#compare-hash").is_disabled()
        import hashlib
        sample=page.locator("#sample").input_value()
        expected=hashlib.sha256(sample.encode("utf8")).hexdigest()
        page.locator("#make-baseline").click();page.wait_for_function("s=>document.querySelector('#baseline-value').textContent===s",arg=expected)
        page.locator("#compare-hash").click();page.wait_for_selector("#hash-feedback:text('Khớp mốc')")
        page.locator("#sample").fill(sample.replace("8","9"));page.locator("#compare-hash").click()
        page.wait_for_selector("#hash-feedback:text('Khác mốc')")
        page.locator("#sample").fill(sample);page.locator("#compare-hash").click();page.wait_for_selector("#hash-feedback:text('Khớp mốc')")
        print("4 numeric labs, real SHA-256 integrity lab and 4 written assignments validated",flush=True)

        nav("exam");click("start-exam");page.wait_for_selector("[data-action=submit-exam]")
        click("submit-exam");assert "Còn câu chưa làm" in text("#exam-status")
        ids=page.evaluate("JSON.parse(localStorage.getItem('d23-cloud-classroom-v1')).exam.ids")
        for ix,id in enumerate(ids,1):
            nav("exam/"+str(ix));answer("exam-answer",EXAM[id] if ix!=5 else (EXAM[id]+1)%3)
            if ix==2:
                page.reload();assert page.locator(".opt.chosen").count()==1
            assert page.locator(".feedback").count()==0
        # Grades against an independently transcribed answer key, after one intentional mistake.
        click("submit-exam");assert "Đúng 16 / 17" in text("h1")
        nav("review");assert page.locator(f'[href="#learn/{ids[4]}"]').count()>0
        nav("exam");click("new-exam")
        new=page.evaluate("JSON.parse(localStorage.getItem('d23-cloud-classroom-v1')).exam")
        assert new["bank"]=="B" and new["answers"]=={} and not new["done"] and set(new["ids"])==set(IDS)
        nav("review");assert page.locator(f'[href="#learn/{ids[4]}"]').count()>0
        for ix,id in enumerate(new["ids"],1):
            nav("exam/"+str(ix));answer("exam-answer",EXAM_B[id])
        click("submit-exam");assert "Đúng 17 / 17" in text("h1")
        print("Held-out exam A 16/17 then distinct exam B 17/17 with shuffled options; remediation and persistence verified",flush=True)
        page.set_viewport_size({"width":360,"height":780})
        for route in ["home","learn/3.3","video/4","lab/3","integrity","exam","essay/2","review"]:
            nav(route)
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),route
        nav("learn/3.3");page.locator("#jump").select_option("4.4");page.wait_for_selector('h1:has-text("ranh giới")')
        assert not errors,errors
        assert not [r for r in requests if r.startswith(("http:","https:"))],requests
        print("360px layout, mobile jump, no JS exceptions or remote HTTP dependencies",flush=True)
        ctx.close();browser.close()


if __name__=="__main__":
    run()
