// The game in the system's own WebKit, the engine of Safari, without touching Safari itself or its settings.
// swiftc -O tools/webkit.swift -o /tmp/kh-webkit && /tmp/kh-webkit Khanates.dev.html OUTDIR   — opens the page, plays a little, prints what it found, saves pictures
import Cocoa
import WebKit
let file = URL(fileURLWithPath: CommandLine.arguments[1]), out = CommandLine.arguments[2]
final class T: NSObject, WKNavigationDelegate, WKScriptMessageHandler {
  let web: WKWebView, win: NSWindow; var bad = 0, step = 0; let t0 = Date()
  // name, script (may await), seconds to wait, picture
  let steps: [(String, String, Double, Bool)] = [
    ("engine", "return navigator.userAgent.replace(/^.*AppleWebKit/, 'WebKit') + ' webgl2 ' + !!GFX.r.getContext().createVertexArray + ' haze pass ' + POST.on + ', script and world ' + Math.round(performance.timing.domComplete - performance.timing.responseEnd) + ' ms' + ', since opening: ' + ['responseStart','responseEnd','domInteractive','domComplete','loadEventEnd'].map(k=>k+' '+(performance.timing[k]-performance.timing.navigationStart)).join(', ')", 1, true),
    ("start", "pickF='bak'; const t=performance.now(); A.start(); closeModal(); while(!Object.keys(AR.pos).length&&performance.now()-t<30000)await new Promise(r=>setTimeout(r,50)); return 'first picture after '+Math.round(performance.now()-t)+' ms'", 2, true),
    ("near", "const a=Object.values(G.armies).find(a=>a.f==='bak'); V.dist=11; V.yaw=0; V.tx=AR.pos[a.id][0]; V.tz=AR.pos[a.id][2]; reqDraw(); return 'near'", 3, true),
    ("pace near", "return await window.__pace(90)", 1, false),
    ("middle", "V.dist=110; reqDraw(); return await window.__pace(90)", 1, true),
    ("far", "V.dist=700; reqDraw(); return await window.__pace(90)", 1, true),
    ("season", "const s=G.season; const b=[...document.querySelectorAll('button')].find(b=>/End season/.test(b.textContent)); const t=performance.now(); b.click(); await new Promise(r=>setTimeout(r,300)); const any=[...document.querySelectorAll('button')].find(b=>/season anyway/.test(b.textContent)); if(any)any.click(); while(G.season===s&&performance.now()-t<20000)await new Promise(r=>setTimeout(r,50)); if(G.season===s)throw new Error('the season did not end: '+document.body.innerText.slice(-300)); return Math.round(performance.now()-t)+' ms, season '+s+' -> '+G.season+', armies '+Object.keys(AR.pos).length", 2, true),
    ("gl", "const e=GFX.r.getContext().getError(); const bad=GFX.r.info.programs.filter(p=>p.diagnostics&&!p.diagnostics.runnable).length; return 'gl error '+e+', broken shaders '+bad+' of '+GFX.r.info.programs.length+', warriors '+Object.keys(HO.cr).join(' ')+', haze '+!!FOG.want", 0, false)]
  override init() {
    let c = WKWebViewConfiguration(), u = WKUserContentController(); c.userContentController = u; c.websiteDataStore = .nonPersistent()
    web = WKWebView(frame: NSRect(x: 0, y: 0, width: 1440, height: 900), configuration: c); win = NSWindow(contentRect: web.frame, styleMask: [.borderless], backing: .buffered, defer: false); super.init()
    u.add(self, name: "log"); u.addUserScript(WKUserScript(source: "addEventListener('error',e=>webkit.messageHandlers.log.postMessage('JS ERROR '+e.message+' '+e.lineno));addEventListener('unhandledrejection',e=>webkit.messageHandlers.log.postMessage('REJECTED '+e.reason));{const o=console.error;console.error=(...a)=>{webkit.messageHandlers.log.postMessage('CONSOLE '+a.join(' ').slice(0,600));o(...a)}};window.__pace=async n=>{const f=[];let l=performance.now();for(let i=0;i<n;i++){reqDraw();await new Promise(requestAnimationFrame);const t=performance.now();f.push(t-l);l=t}f.sort((a,b)=>a-b);return 'frame median '+f[n>>1].toFixed(1)+' ms, p95 '+f[(n*.95)|0].toFixed(1)+' ms'}", injectionTime: .atDocumentStart, forMainFrameOnly: true))
    web.navigationDelegate = self; win.title = "Khanates: WebKit test"; win.contentView = web; win.ignoresMouseEvents = true; win.hasShadow = false; if let f = NSScreen.main?.frame { win.setFrameOrigin(NSPoint(x: f.maxX - 2, y: f.minY - 898)) } /* only a two-point corner is on the screen: out of the user's way, yet not counted as hidden, or the page would stop drawing */; win.orderFrontRegardless(); web.loadFileURL(file, allowingReadAccessTo: file.deletingLastPathComponent())
  }
  func userContentController(_ u: WKUserContentController, didReceive m: WKScriptMessage) { bad += 1; print("  !", m.body) }
  func webView(_ w: WKWebView, didFinish n: WKNavigation!) { print("page loaded in", String(format: "%.1f s", Date().timeIntervalSince(t0))); DispatchQueue.main.asyncAfter(deadline: .now() + 4) { self.next() } }
  func webViewWebContentProcessDidTerminate(_ w: WKWebView) { print("THE PAGE PROCESS DIED"); print("WEBKIT FAULT"); exit(1) }
  func next() {
    if step >= steps.count { print(bad == 0 ? "WEBKIT CLEAN" : "WEBKIT FAULT: \(bad)"); exit(bad == 0 ? 0 : 1) }
    let s = steps[step]; step += 1
    web.callAsyncJavaScript(s.1, arguments: [:], in: nil, in: .page) { r in
      switch r { case .success(let v): print(s.0 + ":", v); if s.0 == "gl", !"\(v)".hasPrefix("gl error 0, broken shaders 0") { self.bad += 1 }
      case .failure(let e): self.bad += 1; print(s.0 + ": FAILED", (e as NSError).userInfo["WKJavaScriptExceptionMessage"] ?? e) }
      DispatchQueue.main.asyncAfter(deadline: .now() + s.2) { if !s.3 { self.next(); return }
        self.web.takeSnapshot(with: nil) { im, _ in if let t = im?.tiffRepresentation, let b = NSBitmapImageRep(data: t), let j = b.representation(using: .jpeg, properties: [.compressionFactor: 0.8]) { try? j.write(to: URL(fileURLWithPath: out + "/wk_" + s.0.replacingOccurrences(of: " ", with: "_") + ".jpg")) }; self.next() } } }
  }
}
setvbuf(stdout, nil, _IOLBF, 0); let app = NSApplication.shared; app.setActivationPolicy(.accessory); let t = T(); DispatchQueue.main.asyncAfter(deadline: .now() + 110) { print("TIMED OUT"); exit(2) }; app.run()
