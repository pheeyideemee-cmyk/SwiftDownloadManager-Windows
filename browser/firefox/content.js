(() => {
  if (window.__swiftDMInstalled) return; window.__swiftDMInstalled = true;
  const isMedia = u => /\.(mp4|m4v|webm|mov|mp3|m4a|aac|ogg|wav|flac)(\?|#|$)/i.test(u || "");
  function scan() {
    const found = new Map();
    document.querySelectorAll("video,audio").forEach(el => {
      const u=el.currentSrc || el.src; if(u && /^https?:/.test(u)) found.set(u,{url:u,title:el.getAttribute("title")||document.title});
      el.querySelectorAll("source").forEach(s=>{if(s.src && /^https?:/.test(s.src)) found.set(s.src,{url:s.src,title:document.title});});
    });
    document.querySelectorAll("a[href]").forEach(a=>{if(isMedia(a.href)) found.set(a.href,{url:a.href,title:a.textContent.trim()||document.title});});
    try { performance.getEntriesByType("resource").forEach(e=>{if(isMedia(e.name)&&/^https?:/.test(e.name)) found.set(e.name,{url:e.name,title:document.title});}); } catch(e){}
    return [...found.values()].slice(0,100);
  }
  chrome.runtime.onMessage.addListener((msg,_sender,sendResponse)=>{
    if(msg.type==="SWIFT_SCAN"){sendResponse({items:scan(),page:location.href});}
  });
  const observer=new MutationObserver(()=>{});
  observer.observe(document.documentElement,{childList:true,subtree:true});
})();