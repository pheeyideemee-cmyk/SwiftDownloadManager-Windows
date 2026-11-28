import os, re, time, json, queue, threading, urllib.request
from urllib.parse import urlparse, unquote
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

APP="Swift Download Manager Pro"
CHUNK=256*1024
QUEUE_FILE=os.path.join(os.environ.get("LOCALAPPDATA",os.path.expanduser("~")), "SwiftDownloadManager", "browser_queue.json")

def clean_name(s):
    s=re.sub(r'[<>:"/\\\\|?*\\x00-\\x1f]','_',s).strip(" .")
    return s or "download"

class Task:
    def __init__(self,url,folder,notify):
        self.url=url; self.folder=folder; self.name=clean_name(os.path.basename(unquote(urlparse(url).path)) or "download")
        self.path=os.path.join(folder,self.name); self.part=self.path+".part"; self.notify=notify
        self.state="Queued"; self.total=0; self.done=0; self.speed=0; self.error=""
        self.pause_flag=threading.Event(); self.cancel_flag=threading.Event(); self.thread=None
    def start(self):
        if self.thread and self.thread.is_alive(): return
        self.pause_flag.clear(); self.cancel_flag.clear()
        self.thread=threading.Thread(target=self.run,daemon=True); self.thread.start()
    def pause(self): self.pause_flag.set()
    def cancel(self): self.cancel_flag.set(); self.pause_flag.clear()
    def run(self):
        os.makedirs(self.folder,exist_ok=True)
        try:
            prior=os.path.getsize(self.part) if os.path.exists(self.part) else 0
            headers={"User-Agent":"SwiftDownloadManagerPro/2.0"}
            if prior: headers["Range"]=f"bytes={prior}-"
            self.state="Connecting"; self.notify(self)
            with urllib.request.urlopen(urllib.request.Request(self.url,headers=headers),timeout=30) as r:
                if prior and getattr(r,"status",200)!=206: prior=0
                length=r.headers.get("Content-Length")
                self.total=prior+int(length) if length and length.isdigit() else 0
                self.done=prior; mode="ab" if prior else "wb"
                self.state="Downloading"; self.notify(self)
                last=time.time(); lastn=self.done
                with open(self.part,mode) as f:
                    while True:
                        if self.cancel_flag.is_set(): self.state="Cancelled"; break
                        if self.pause_flag.is_set(): self.state="Paused"; break
                        data=r.read(CHUNK)
                        if not data:
                            os.replace(self.part,self.path); self.state="Completed"; break
                        f.write(data); self.done+=len(data)
                        now=time.time()
                        if now-last>=.5:
                            self.speed=(self.done-lastn)/(now-last); last=now; lastn=self.done; self.notify(self)
            self.speed=0
        except Exception as e: self.state="Error"; self.error=str(e); self.speed=0
        self.notify(self)

class UI:
    def __init__(self,root):
        self.root=root; root.title(APP); root.geometry("1020x620"); root.minsize(800,500)
        self.folder=os.path.join(os.path.expanduser("~"),"Downloads"); self.tasks=[]; self.events=queue.Queue()
        self.build(); root.after(150,self.refresh); root.after(1000,self.read_browser_queue)
    def build(self):
        style=ttk.Style()
        try: style.theme_use("vista")
        except: pass
        header=ttk.Frame(self.root,padding=14); header.pack(fill="x")
        ttk.Label(header,text="SWIFT DOWNLOAD MANAGER PRO",font=("Segoe UI",16,"bold")).pack(anchor="w")
        ttk.Label(header,text="Browser capture • Download queue • Pause and resume",foreground="#477").pack(anchor="w",pady=(2,10))
        row=ttk.Frame(header); row.pack(fill="x")
        self.url=tk.StringVar(); ttk.Entry(row,textvariable=self.url).pack(side="left",fill="x",expand=True)
        ttk.Button(row,text="Add URL",command=self.add).pack(side="left",padx=6)
        ttk.Button(row,text="Choose folder",command=self.choose).pack(side="left")
        bar=ttk.Frame(self.root,padding=(14,0,14,8)); bar.pack(fill="x")
        for label,cmd in [("Start / Resume",self.start),("Pause",self.pause),("Cancel",self.cancel),("Remove",self.remove),("Open folder",self.open_folder)]:
            ttk.Button(bar,text=label,command=cmd).pack(side="left",padx=(0,6))
        cols=("name","size","progress","speed","status","source")
        self.tree=ttk.Treeview(self.root,columns=cols,show="headings")
        for c,t in zip(cols,("File","Size","Progress","Speed","Status","Source")): self.tree.heading(c,text=t)
        for c,w in zip(cols,(280,90,100,110,120,120)): self.tree.column(c,width=w)
        self.tree.pack(fill="both",expand=True,padx=14,pady=8)
        self.status=tk.StringVar(value="Ready • Add a direct link or use the browser extension.")
        ttk.Label(self.root,textvariable=self.status,relief="sunken",padding=6).pack(fill="x",side="bottom")
    def add(self,url=None,source="Manual"):
        u=(url or self.url.get()).strip()
        if not u.startswith(("http://","https://")): return
        t=Task(u,self.folder,lambda x:self.events.put(x)); t.source=source; self.tasks.append(t)
        self.tree.insert("","end",iid=str(id(t)),values=(t.name,"—","0%","—","Queued",source)); self.url.set("")
        self.status.set("Added: "+t.name)
    def selected(self):
        s=self.tree.selection()
        return next((t for t in self.tasks if s and str(id(t))==s[0]),None)
    def start(self):
        t=self.selected()
        if t: t.start()
    def pause(self):
        t=self.selected()
        if t: t.pause()
    def cancel(self):
        t=self.selected()
        if t: t.cancel()
    def remove(self):
        t=self.selected()
        if t and (not t.thread or not t.thread.is_alive()):
            self.tasks.remove(t); self.tree.delete(str(id(t)))
    def choose(self):
        d=filedialog.askdirectory(initialdir=self.folder)
        if d: self.folder=d
    def open_folder(self):
        os.makedirs(self.folder,exist_ok=True)
        try: os.startfile(self.folder)
        except: messagebox.showinfo("Folder",self.folder)
    def read_browser_queue(self):
        try:
            os.makedirs(os.path.dirname(QUEUE_FILE),exist_ok=True)
            if os.path.exists(QUEUE_FILE):
                with open(QUEUE_FILE,encoding="utf-8") as f: items=json.load(f)
                if isinstance(items,list) and items:
                    for item in items:
                        if isinstance(item,str): self.add(item,"Browser")
                        elif isinstance(item,dict) and item.get("url"): self.add(item["url"],"Browser")
                    open(QUEUE_FILE,"w",encoding="utf-8").write("[]")
        except Exception as e: self.status.set("Browser queue: "+str(e))
        self.root.after(1000,self.read_browser_queue)
    def refresh(self):
        try:
            while True:
                t=self.events.get_nowait()
                if not self.tree.exists(str(id(t))): continue
                size=self.fmt(t.total) if t.total else "Unknown"
                pct=f"{min(100,t.done*100/t.total):.1f}%" if t.total else self.fmt(t.done)
                speed=self.fmt(t.speed)+"/s" if t.speed else "—"
                self.tree.item(str(id(t)),values=(t.name,size,pct,speed,t.state,getattr(t,"source","Manual")))
                self.status.set(t.error if t.state=="Error" else f"{t.name}: {t.state}")
        except queue.Empty: pass
        self.root.after(150,self.refresh)
    @staticmethod
    def fmt(n):
        n=float(n or 0)
        for u in ("B","KB","MB","GB","TB"):
            if n<1024 or u=="TB": return f"{n:.1f} {u}"
            n/=1024
if __name__=="__main__":
    r=tk.Tk(); UI(r); r.mainloop()
