import asyncio
from playwright.async_api import async_playwright
U='https://rgwebd.github.io/primecaredental-demo/'
S='/workspace/primecaredental/shots/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        # intro door mid-swing
        c=await b.new_context(viewport={'width':1440,'height':900}); pg=await c.new_page()
        await pg.goto(U,wait_until='domcontentloaded'); await pg.wait_for_timeout(1100); await pg.screenshot(path=S+'hl_intro_door_1440.png')
        await pg.wait_for_timeout(700); await pg.screenshot(path=S+'hl_intro_swing_1440.png'); await c.close()
        for w,h in [(1440,900),(390,844)]:
            c=await b.new_context(viewport={'width':w,'height':h}); await c.add_init_script("try{sessionStorage.setItem('pcd-door','1')}catch(e){}")
            pg=await c.new_page(); await pg.goto(U,wait_until='load'); await pg.wait_for_timeout(2500)
            await pg.screenshot(path=S+f'final_home_hero_{w}.png')
            y=0
            while y < await pg.evaluate('document.body.scrollHeight'):
                await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(60); y+=400
            await pg.wait_for_timeout(1500)
            top=await pg.evaluate("document.querySelector('.guide-wrap').closest('section').getBoundingClientRect().top+scrollY")
            await pg.evaluate(f'scrollTo(0,{top})'); await pg.wait_for_timeout(400)
            await pg.click('#tab-implants'); await pg.wait_for_timeout(900)
            await pg.screenshot(path=S+f'hl_shade_guide_{w}.png')
            top=await pg.evaluate("document.querySelector('.wk-wrap').getBoundingClientRect().top+scrollY-120")
            await pg.evaluate(f'scrollTo(0,{top})'); await pg.wait_for_timeout(800)
            await pg.screenshot(path=S+f'hl_week_hours_{w}.png')
            await c.close()
        await b.close()
asyncio.run(main())
