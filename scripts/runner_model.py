"""Run a checksum-pinned language model on the ephemeral GitHub runner."""
import os
import subprocess
import tempfile
import time
from pathlib import Path
from urllib.request import urlopen
from functools import lru_cache

@lru_cache
def start():
    try:
        with urlopen("http://127.0.0.1:8787/health",timeout=2) as r:
            if r.status==200:return True
    except OSError:pass
    root=Path(tempfile.mkdtemp())
    env={"PATH":"/usr/local/bin:/usr/bin:/bin","HOME":str(root)}
    for url,name,digest in [
        ("https://github.com/ggml-org/llama.cpp/releases/download/b7231/llama-b7231-bin-ubuntu-x64.tar.gz",
         "runtime.tgz","926529fc65139095c6a41469898556da3ef2ca57646785cd7a497a81be91c79f"),
        ("https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF/resolve/a06e946bb6b655725eafa393f4a9745d460374c9/Qwen3-4B-Instruct-2507-Q4_K_M.gguf",
         "editor.gguf","3605803b982cb64aead44f6c1b2ae36e3acdb41d8e46c8a94c6533bc4c67e597")]:
        subprocess.run(["curl","-fsSL","--max-time","240","--retry","2",url,"-o",name],cwd=root,env=env,check=True)
        subprocess.run(["sha256sum","-c","-"],input=f"{digest}  {name}\n",text=True,cwd=root,env=env,check=True)
    subprocess.run(["tar","xzf","runtime.tgz"],cwd=root,env=env,check=True)
    binary=next(root.rglob("llama-server"))
    env["LD_LIBRARY_PATH"]=str(binary.parent)
    proc=subprocess.Popen([str(binary),"-m","editor.gguf","--host","127.0.0.1","--port","8787",
                           "-c","16384","-np","1","-t",str(len(os.sched_getaffinity(0)))],
                          cwd=root,env=env,stdout=subprocess.DEVNULL,stderr=(root/"log").open("w"))
    for _ in range(90):
        if proc.poll() is not None:
            raise RuntimeError((root/"log").read_text()[-500:])
        try:
            with urlopen("http://127.0.0.1:8787/health",timeout=2) as r:
                if r.status==200:return True
        except OSError:time.sleep(1)
    raise RuntimeError("Local engine timed out")
