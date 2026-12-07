from playwright.sync_api import sync_playwright
import json, sys

BASE='https://study-room-two-opal.vercel.app'
out=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for vp in [{'width':1440,'height':900,'name':'desktop'},{'width':390,'height':844,'name':'mobile'}]:
        ctx=b.new_context(viewport={'width':vp['width'],'height':vp['height']}, device_scale_factor=1)
        for page_name in ['mdeet.html','tuunsa.html']:
            page=ctx.new_page()
            errs=[]; fails=[]; bad=[]
            page.on('console', lambda m: errs.append(m.text) if m.type=='error' else None)
            page.on('pageerror', lambda e: errs.append('pageerror: '+str(e)))
            page.on('requestfailed', lambda r: fails.append(r.url+' '+str(r.failure)))
            page.on('response', lambda r: bad.append((r.status,r.url)) if r.status>=400 else None)
            page.goto(BASE+'/'+page_name, wait_until='networkidle')
            title=page.title()
            overflow=page.evaluate("document.documentElement.scrollWidth - window.innerWidth")
            # switch to new chapter
            target='view-ch04' if page_name=='mdeet.html' else 'view-ch03'
            page.click(f'.nav-btn[data-target="{target}"]')
            page.wait_for_timeout(300)
            h1=page.inner_text(f'#{target} header h1')
            qcount=page.eval_on_selector_all(f'#{target} .q-item','els=>els.length')
            # quiz interaction
            first=f'#{target} .q-item'
            page.eval_on_selector(first,'el=>el.scrollIntoView()')
            page.click(first+' .choice-btn')
            page.wait_for_timeout(200)
            opened=page.eval_on_selector(first+' .q-exp','el=>el.classList.contains("open")')
            corr=page.eval_on_selector_all(first+' .choice-btn.correct','els=>els.length')
            wrong=page.eval_on_selector_all(first+' .choice-btn.wrong','els=>els.length')
            # answer toggle (mdeet)
            toggle=None
            if page_name=='mdeet.html':
                page.eval_on_selector(f'#{target} .ak-toggle','el=>el.scrollIntoView()')
                page.click(f'#{target} .ak-toggle')
                page.wait_for_timeout(200)
                toggle=page.eval_on_selector(f'#{target} .ak-body','el=>el.classList.contains("collapsed")')
            page.screenshot(path=f'.check/shots/{page_name.replace(".html","")}-{vp["name"]}.png', full_page=True)
            print(json.dumps({'vp':vp['name'],'page':page_name,'title':title,'h1':h1,'q':qcount,
                              'overflow_px':overflow,'exp_open':opened,'correct':corr,'wrong':wrong,
                              'ak_collapsed_after_click':toggle,'console_errors':errs[:5],
                              'request_failed':fails[:5],'http_errors':bad[:5]},ensure_ascii=False))
            page.close()
        ctx.close()
    b.close()
