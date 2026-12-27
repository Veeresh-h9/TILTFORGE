from playwright.sync_api import sync_playwright
from pathlib import Path
import json, base64, re, mimetypes
project=Path(__file__).resolve().parent.parent
root=project/'frontend'
assets={}
for f in (root/'assets').rglob('*'):
 if f.is_file() and f.suffix.lower() in ('.png','.jpg') and ('/ui/' in str(f) or '/tutorial/' in str(f) or '/branding/' in str(f) or '/backgrounds/' in str(f) or f.name=='base_color.png'):
  if '/branding/' in str(f) and f.name not in ('logo_transparent.png','app_icon_128.png','app_icon_32.png'):continue
  if '/backgrounds/' in str(f) and f.name!='gameplay.jpg':continue
  assets[str(f.relative_to(root))]='data:'+mimetypes.guess_type(str(f))[0]+';base64,'+base64.b64encode(f.read_bytes()).decode()
def load(page,saved=None):
 page.set_content('<html><head><meta name="viewport" content="width=device-width, initial-scale=1"></head><body><main id="app"><canvas id="board"></canvas><div id="screen"></div><div id="overlay" hidden></div><div id="toast"></div></main></body></html>')
 css=(root/'src/style.css').read_text();css=re.sub(r"url\('\.\./(assets/[^']+)'\)",lambda m:"url('"+assets.get(m[1],'')+"')",css);page.add_style_tag(content=css)
 page.evaluate('''([assets,saved])=>{window.assetData=assets;let store=saved||{};Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>store[k]??null,setItem:(k,v)=>store[k]=v}});window.__testStore=store;window.Audio=class{constructor(){this.volume=1;this.currentTime=0;}play(){return Promise.resolve()}pause(){}};let native=Object.getOwnPropertyDescriptor(HTMLImageElement.prototype,'src');Object.defineProperty(HTMLImageElement.prototype,'src',{get:native.get,set:function(v){native.set.call(this,assets[v]||v)}});let fix=()=>document.querySelectorAll('img[src^="assets/"]').forEach(i=>{let k=i.getAttribute('src');if(assets[k])i.src=assets[k]});new MutationObserver(fix).observe(document.body,{childList:true,subtree:true});}''',[assets,saved])
 for name in ('core','levels','renderer','game'):page.add_script_tag(content=(root/f'src/{name}.js').read_text())
 page.wait_for_timeout(150)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--allow-file-access-from-files'])
 page=b.new_page(viewport={'width':1440,'height':900},device_scale_factor=1)
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 load(page);page.wait_for_timeout(600)
 page.screenshot(path=str(project/'screenshots/01-splash-desktop.png'))
 page.get_by_role('button',name='ENTER THE FORGE').click();page.wait_for_timeout(250);page.screenshot(path=str(project/'screenshots/02-menu-desktop.png'))
 page.get_by_role('button',name='Select Level',exact=True).click();page.wait_for_timeout(150);page.screenshot(path=str(project/'screenshots/03-levels-desktop.png'))
 assert page.get_by_role('button',name='Level 2, locked').is_disabled()
 page.get_by_role('button',name='Level 1, available').click();page.wait_for_timeout(300);page.screenshot(path=str(project/'screenshots/04-game-desktop.png'))
 # Capture original tutorial art from engine with controlled level objects.
 page.evaluate('''() => { const c=document.createElement('canvas'); c.id='tutorialcanvas'; c.style='position:fixed;left:0;top:0;width:720px;height:500px;background:radial-gradient(ellipse,#9d401b,#1b110c);z-index:99';document.body.append(c); window.artRenderer=new ForgeRenderer(c); }''')
 levels=json.loads((project/'docs/levels.json').read_text())
 for name,i in [('roll',0),('goal',1),('fragile',20),('switch',30),('split',60),('controls',2)]:
  if name=='roll':l={'id':0,'tiles':[{'x':i,'z':0,'type':'normal'} for i in range(4)],'start':{'x':0,'z':0,'o':'U'},'goal':{'x':3,'z':0}}
  elif name=='goal':l={'id':0,'tiles':[{'x':0,'z':0,'type':'normal'},{'x':1,'z':0,'type':'normal'},{'x':2,'z':0,'type':'normal'},{'x':3,'z':0,'type':'goal'},{'x':2,'z':1,'type':'normal'}],'start':{'x':1,'z':0,'o':'X'},'goal':{'x':3,'z':0}}
  elif name=='fragile':l={'id':0,'tiles':[{'x':0,'z':0,'type':'normal'},{'x':1,'z':0,'type':'fragile'},{'x':2,'z':0,'type':'fragile'},{'x':3,'z':0,'type':'goal'}],'start':{'x':1,'z':0,'o':'X'},'goal':{'x':3,'z':0}}
  elif name=='switch':l={'id':0,'tiles':[{'x':0,'z':0,'type':'normal'},{'x':1,'z':0,'type':'soft','group':0},{'x':2,'z':0,'type':'bridge','group':0},{'x':3,'z':0,'type':'bridge','group':0},{'x':4,'z':0,'type':'goal'},{'x':1,'z':1,'type':'heavy','group':1}],'start':{'x':0,'z':0,'o':'U'},'goal':{'x':4,'z':0},'initialMask':1}
  elif name=='split':l={'id':0,'tiles':[{'x':0,'z':0,'type':'normal'},{'x':1,'z':0,'type':'splitter'},{'x':2,'z':0,'type':'normal'},{'x':3,'z':0,'type':'normal'},{'x':3,'z':1,'type':'normal'}],'start':{'x':0,'z':0,'o':'U'},'goal':{'x':3,'z':1}}
  else:l=levels[i]
  page.evaluate('''([l,name])=>{let s=ForgeCore.initial(l);if(name==='split'){s.b=null;s.split=[{x:0,z:0},{x:3,z:0}];s.active=0;}artRenderer.set(l,s,true);}''',[l,name]);page.wait_for_timeout(130);page.locator('#tutorialcanvas').screenshot(path=str(root/f'assets/tutorial/{name}.png'))
 page.evaluate("document.getElementById('tutorialcanvas').remove()")
 for f in (root/'assets/tutorial').glob('*.png'):
  assets[str(f.relative_to(root))]='data:image/png;base64,'+base64.b64encode(f.read_bytes()).decode()
 page.evaluate('(a)=>Object.assign(window.assetData,a)',assets)
 # wrong action produces failure, retry then verified path.
 bad=page.evaluate('''()=>{let l=FORGE_LEVELS[0];return ForgeCore.actions.find(a=>ForgeCore.step(l,ForgeCore.initial(l),a)?.fail)}''')
 key={'up':'ArrowUp','down':'ArrowDown','left':'ArrowLeft','right':'ArrowRight','swap':'Space'}
 if bad:
  page.keyboard.press(key[bad]);page.wait_for_timeout(850);assert page.get_by_role('dialog',name='Level failed').is_visible();page.screenshot(path=str(project/'screenshots/05-failure-desktop.png'));page.get_by_role('button',name='Retry').click()
 page.keyboard.press('Escape');assert page.get_by_role('dialog',name='Paused').is_visible();page.screenshot(path=str(project/'screenshots/06-pause-desktop.png'));page.get_by_role('button',name='Resume').click()
 for a in levels[0]['solution']:
  page.keyboard.press(key[a]);page.wait_for_timeout(780)
 assert page.get_by_role('dialog',name='Level completed').is_visible();page.screenshot(path=str(project/'screenshots/07-complete-desktop.png'))
 page.get_by_role('button',name='Next level').click();assert page.get_by_text('LEVEL 02',exact=False).is_visible();saved=page.evaluate('window.__testStore');page.close();page=b.new_page(viewport={'width':1440,'height':900},device_scale_factor=1);page.on('pageerror',lambda e:errors.append(str(e)));load(page,saved);page.get_by_role('button',name='ENTER THE FORGE').click();assert 'Level 2' in page.get_by_role('button',name='Continue').inner_text()
 page.get_by_role('button',name='Settings',exact=True).click();page.screenshot(path=str(project/'screenshots/08-settings-desktop.png'));page.get_by_role('button',name='Back').click();page.get_by_role('button',name='How to Play').click();page.screenshot(path=str(project/'screenshots/09-tutorial-desktop.png'));page.get_by_role('button',name='Back').click();page.get_by_role('button',name='Progress',exact=True).click();page.screenshot(path=str(project/'screenshots/10-progress-desktop.png'))
 page.get_by_role('button',name='Reset all progress').click();page.screenshot(path=str(project/'screenshots/11-reset-desktop.png'));page.get_by_role('button',name='Cancel').click()
 for dim,label in [((390,844),'mobile'),((844,390),'landscape'),((834,1194),'tablet')]:
  m=b.new_page(viewport={'width':dim[0],'height':dim[1]},has_touch=True,is_mobile=True,device_scale_factor=1);m.on('pageerror',lambda e:errors.append(str(e)));load(m);m.wait_for_timeout(200);m.get_by_role('button',name='ENTER THE FORGE').click();m.screenshot(path=str(project/f'screenshots/12-menu-{label}.png'));m.get_by_role('button',name='Continue').click();m.wait_for_timeout(250);m.screenshot(path=str(project/f'screenshots/13-game-{label}.png'));assert m.get_by_role('button',name='Roll up').is_visible();a=levels[0]['solution'][0];m.get_by_role('button',name='Roll '+a).click();m.wait_for_timeout(350);assert '1' in m.locator('.stat').first.inner_text();m.close()
 print('Browser errors:',errors);assert not errors
 b.close()
