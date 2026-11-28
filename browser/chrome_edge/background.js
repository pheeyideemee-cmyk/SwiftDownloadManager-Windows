chrome.runtime.onMessage.addListener((msg,_sender,sendResponse)=>{
 if(msg.type==="SWIFT_SEND"){
  chrome.runtime.sendNativeMessage("com.swiftdm.host",{url:msg.item.url,title:msg.item.title||""},response=>{
   if(chrome.runtime.lastError) sendResponse({ok:false,error:chrome.runtime.lastError.message});
   else sendResponse(response||{ok:false});
  }); return true;
 }
});
chrome.runtime.onInstalled.addListener(()=>{
 chrome.contextMenus.create({id:"swift-download-link",title:"Send link to Swift Download Manager",contexts:["link","video","audio"]});
});
chrome.contextMenus.onClicked.addListener((info,tab)=>{
 const u=info.linkUrl||info.srcUrl;
 if(u) chrome.runtime.sendNativeMessage("com.swiftdm.host",{url:u,title:tab&&tab.title||""},()=>{});
});