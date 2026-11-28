# Native Messaging host: receives browser extension messages and queues URLs for the desktop app.
import sys, struct, json, os, re
QUEUE=os.path.join(os.environ.get("LOCALAPPDATA",os.path.expanduser("~")),"SwiftDownloadManager","browser_queue.json")
def read_msg():
    raw=sys.stdin.buffer.read(4)
    if len(raw)!=4: return None
    n=struct.unpack("<I",raw)[0]
    data=sys.stdin.buffer.read(n)
    return json.loads(data.decode("utf-8"))
def write_msg(obj):
    b=json.dumps(obj).encode("utf-8")
    sys.stdout.buffer.write(struct.pack("<I",len(b))+b); sys.stdout.buffer.flush()
def main():
    msg=read_msg()
    if not isinstance(msg,dict): return
    url=msg.get("url","")
    if not isinstance(url,str) or not re.match(r"^https?://",url): write_msg({"ok":False,"error":"Invalid URL"}); return
    os.makedirs(os.path.dirname(QUEUE),exist_ok=True)
    try:
        with open(QUEUE,encoding="utf-8") as f: items=json.load(f)
        if not isinstance(items,list): items=[]
    except: items=[]
    if not any((x.get("url") if isinstance(x,dict) else x)==url for x in items):
        items.append({"url":url,"title":str(msg.get("title",""))[:250]})
    with open(QUEUE,"w",encoding="utf-8") as f: json.dump(items,f)
    write_msg({"ok":True,"queued":True})
if __name__=="__main__": main()
