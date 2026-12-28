"""Plays the game in a headless browser. Run: python3 tests/smoke.py"""
from pathlib import Path
from playwright.sync_api import sync_playwright

PAGE = (Path(__file__).parent.parent / "index.html").resolve().as_uri()

MATCHES = """()=>{game.bots[0]=true;const out=[];for(let k=0;k<4;k++){game.begin();let n=0;
  while(game.s.phase!=='menu'&&n++<40000)game.step(1/60);out.push(game.s.phase==='menu')}game.bots[0]=false;return out}"""

WEAPONS = """()=>{let bad=0,seen=0;const W=['gren','shot','clus'];for(let m=0;m<4;m++){game.begin();let want='baz',last=-1,n=0;
  while(game.s.phase!=='menu'&&n++<9000){game.step(1/60);const s=game.s;if(s.phase==='turn'&&s.turn!==last){last=s.turn;
  if(s.team===0){seen++;if(s.wep!==want)bad++;want=W[seen%3];game.wep=want}}}}return[seen,bad]}"""

SOUNDS = "()=>Object.keys(game.FX).filter(k=>{try{game.FX[k](30);return false}catch{return true}})"

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_context(viewport={"width": 375, "height": 640}, has_touch=True).new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(PAGE)
    page.wait_for_selector("#load", state="detached")
    page.fill("#nm", "Tester")
    page.tap("#play")
    page.wait_for_timeout(600)
    assert page.evaluate("game.s.sound") == "running", "sound did not start"
    assert page.text_content("#n0") == "Tester", "player name not shown"
    assert page.evaluate(SOUNDS) == [], "a sound effect failed"
    assert all(page.evaluate(MATCHES)), "a match never finished"
    seen, bad = page.evaluate(WEAPONS)
    assert seen and not bad, f"weapon carried over on {bad} of {seen} turns"
    assert not errors, errors
    print("All checks passed")
    browser.close()
