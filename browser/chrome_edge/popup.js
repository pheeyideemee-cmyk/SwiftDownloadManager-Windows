const box=document.getElementById("items"),msg=document.getElementById("msg");
function send(item){chrome.runtime.sendMessage({type:"SWIFT_SEND",item},r=>{msg.textContent=chrome.runtime.lastError?chrome.runtime.lastError.message:(r&&r.ok?"Sent to Swift Download Manager.":"Could not connect. Install the desktop app and native host.");});}
chrome.tabs.query({active:true,currentWindow:true},tabs=>{
 const tab=tabs[0]; if(!tab){box.textContent="No active tab.";return;}
 chrome.tabs.sendMessage(tab.id,{type:"SWIFT_SCAN"},r=>{
  if(chrome.runtime.lastError||!r){box.textContent="This page does not allow extension scanning.";return;}
  box.innerHTML="";
  if(!r.items.length){box.textContent="No directly accessible media links found. Protected or segmented streams may not appear.";return;}
  r.items.forEach(item=>{const d=document.createElement("div");d.className="item";const t=document.createElement("div");t.textContent=item.url;const b=document.createElement("button");b.textContent="Download";b.onclick=()=>send(item);d.append(t,b);box.append(d);});
 });
});