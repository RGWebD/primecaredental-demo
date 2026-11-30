import asyncio,sys
from playwright.async_api import async_playwright
import http.server,threading,functools,socketserver
BASEURL=sys.argv[1]; TAG=sys.argv[2]; PAGES=sys.argv[3].split(',')
if BASEURL=='local':
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*a):pass
    socketserver.TCPServer.allow_reuse_address=True
    srv=socketserver.ThreadingTCPServer(('127.0.0.1',8972),functools.partial(Q,directory='/workspace/primecaredental/site')); threading.Thread(target=srv.serve_forever,daemon=True).start()
    BASEURL='http://127.0.0.1:8972/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h in [(1440,900),(390,844)]:
            ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1)
            await ctx.add_init_script("try{sessionStorage.setItem('pcd-door','1')}catch(e){}")
            pg=await ctx.new_page()
            for n in PAGES:
                await pg.goto(BASEURL+n+'.html',wait_until='domcontentloaded',timeout=60000); await pg.wait_for_timeout(1500)
                y=0
                while y < await pg.evaluate('document.body.scrollHeight'):
                    await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(70); y+=400
                await pg.wait_for_timeout(2500); await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(1500)
                await pg.screenshot(path=f'/workspace/primecaredental/shots/{TAG}_{n}_{w}.png',full_page=True)
                await pg.screenshot(path=f'/workspace/primecaredental/shots/{TAG}_{n}_{w}_top.png')
            await ctx.close()
        await b.close()
asyncio.run(main())
