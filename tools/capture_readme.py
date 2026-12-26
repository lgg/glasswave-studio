"""Regenerate the product screenshots using synthetic media; no external assets."""
import base64
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright
from werkzeug.serving import make_server

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tests")]
from app import app
from test_app import audio_bytes

ART = """() => {
    const c=document.createElement('canvas');c.width=c.height=1200;
    const g=c.getContext('2d');
    const base=g.createLinearGradient(0,0,1200,1200);
    base.addColorStop(0,'#100d29');base.addColorStop(.55,'#263653');base.addColorStop(1,'#0a1422');
    g.fillStyle=base;g.fillRect(0,0,1200,1200);
    const aura=g.createRadialGradient(690,460,80,690,460,740);
    aura.addColorStop(0,'#7571d7aa');aura.addColorStop(.48,'#307f9a66');aura.addColorStop(1,'#080c1c00');
    g.fillStyle=aura;g.fillRect(0,0,1200,1200);
    for(let i=0;i<38;i++){
        g.beginPath();
        g.ellipse(600,590,440-i*5.7,275-i*4.4,-.48+i*.017,0,Math.PI*2);
        const grad=g.createLinearGradient(190,840,970,330);
        grad.addColorStop(0,'#5536a000');grad.addColorStop(.27,'#9178ec88');grad.addColorStop(.65,'#c6f8f6dd');grad.addColorStop(1,'#5086af00');
        g.strokeStyle=grad;g.lineWidth=i%5===0?3.4:1.75;g.stroke();
    }
    const orb=g.createRadialGradient(470,440,12,600,570,320);
    orb.addColorStop(0,'#d7e9f4');orb.addColorStop(.16,'#a9c5ed');orb.addColorStop(.57,'#706cba');orb.addColorStop(.84,'#304670');orb.addColorStop(1,'#141534');
    g.save();g.shadowColor='#8093ef';g.shadowBlur=44;g.fillStyle=orb;g.beginPath();g.arc(600,570,235,0,Math.PI*2);g.fill();g.restore();
    g.beginPath();g.arc(600,570,235,Math.PI*1.07,Math.PI*1.76);g.strokeStyle='#c9e8ffb0';g.lineWidth=3;g.stroke();
    g.globalAlpha=.18;
    let seed=381;for(let i=0;i<15000;i++){seed=(seed*1664525+1013904223)>>>0;const x=seed%1200;seed=(seed*1664525+1013904223)>>>0;g.fillStyle=i%3?'#aabde3':'#000';g.fillRect(x,seed%1200,1.3,1.3);}
    g.globalAlpha=1;
    g.font='400 28px Arial';g.fillStyle='#cee2ef';g.textAlign='center';g.fillText('N O C T U R N A L',600,1040);
    g.font='400 13px Arial';g.fillStyle='#91b3c9';g.fillText('S T U D I O   D E M O',600,1078);
    return c.toDataURL('image/png').split(',')[1];
}"""

def main():
    out = ROOT / "docs" / "media"
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as temp:
        folder = Path(temp)
        app.config["DATA_DIR"] = folder / "data"
        server = make_server("127.0.0.1", 0, app, threaded=True)
        worker = threading.Thread(target=server.serve_forever, daemon=True)
        worker.start()
        url = f"http://127.0.0.1:{server.server_port}"
        try:
            with sync_playwright() as pw:
                browser = pw.chromium.launch(headless=True)
                page = browser.new_page(viewport={"width": 1320, "height": 1024}, device_scale_factor=1)
                page.goto(url)
                art = folder / "art.png"
                art.write_bytes(base64.b64decode(page.evaluate(ART)))
                (folder / "test.wav").write_bytes(audio_bytes(24))
                track = folder / "demo.mp3"
                subprocess.run(["ffmpeg","-v","error","-y","-i",str(folder/"test.wav"),"-i",str(art),
                                "-map","0:a","-map","1:v","-c:a","libmp3lame","-b:a","128k","-c:v","png",
                                "-id3v2_version","3","-metadata","title=Nocturnal Drift","-metadata","artist=Glasswave",
                                "-disposition:v","attached_pic",str(track)], check=True)
                def open_mode(mode):
                    result = page.request.post(url+"/upload",multipart={"mode":mode,"file":{
                        "name":"demo.mp3","mimeType":"audio/mpeg","buffer":track.read_bytes()}})
                    if not result.ok:
                        raise RuntimeError(result.text())
                    project = result.json()["project_id"]
                    page.goto(f"{url}/{mode}/{project}")
                open_mode("studio")
                page.wait_for_function("!document.getElementById('exportBtn').disabled",timeout=60000)
                page.locator("#preset").select_option("glass")
                page.evaluate("""()=>{
                    const values={backgroundBlur:22,backgroundBrightness:86,backgroundZoom:120,dynamicsAmount:35,edgeHighlight:48,fresnel:45};
                    for(const [key,value] of Object.entries(values)){
                        const e=document.getElementById('design-'+key);e.value=value;e.dispatchEvent(new Event('input',{bubbles:true}));
                    }
                    const e=document.querySelector('[data-effect="waveform"]');e.checked=true;e.dispatchEvent(new Event('input',{bubbles:true}));
                    const seek=document.getElementById('seek');seek.value=7.6;seek.dispatchEvent(new Event('input',{bubbles:true}));
                }""")
                page.wait_for_timeout(1200)
                page.screenshot(path=str(out/"studio.png"))
                page.set_viewport_size({"width":1320,"height":740})
                open_mode("player")
                page.wait_for_function("document.getElementById('albumArt').complete && document.getElementById('albumArt').naturalWidth>0")
                page.wait_for_function("document.getElementById('audioPlayer').readyState>=1")
                page.evaluate("()=>{const a=document.getElementById('audioPlayer');a.pause();a.currentTime=7.5;}")
                page.mouse.move(660,740)
                page.wait_for_timeout(1200)
                page.screenshot(path=str(out/"player.png"))
                page.goto(url)
                page.wait_for_function("document.querySelector('.home-brand').complete")
                page.screenshot(path=str(folder/"home.png"))
                # The icon is also available as a PNG for GitHub's social preview and other uses.
                page.goto(url+"/static/brand/icon.svg")
                page.set_viewport_size({"width":160,"height":160})
                page.locator("svg").screenshot(path=str(ROOT/"static"/"brand"/"icon.png"),omit_background=True)
                browser.close()
        finally:
            server.shutdown()
            worker.join(timeout=10)
            server.server_close()
    print("Product screenshots generated:", *(p.name for p in out.glob("*.png")))

if __name__ == "__main__":
    main()
