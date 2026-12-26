"""Run `python test_pipeline.py` with the workbench requirements and FFmpeg installed.
Does not call paid providers. No third-party media or account needed.
"""
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
import time
from urllib.error import HTTPError
from urllib.request import Request, urlopen

import uvicorn


def run(base):
    def req(path, body=None):
        data=None if body is None else json.dumps(body).encode()
        with urlopen(Request(base+path, data=data, headers={'Content-Type':'application/json'}), timeout=8) as r:
            return r.read()
    def obj(path, body=None): return json.loads(req(path, body))
    def wait(path):
        for i in range(400):
            state=obj(path)
            if not state['busy']:
                assert not state['error'], state['error']
                return state
            time.sleep(.25)
        raise AssertionError('pipeline timed out')
    def rejected(path, body):
        try: req(path, body)
        except HTTPError as e: assert e.code==400, str(e)
        else: raise AssertionError('invalid request was accepted')
    assert b'CutForge' in req('/')
    pid=obj('/api/demo',{})['id']
    pr='/api/project/'+pid
    md='/api/media/'+pid+'/'
    p=wait(pr)
    assert len(p['shots'])==3 and abs(p['source']['seconds']-12)<.2
    assert len(req(md+p['shots'][0]['ref']))>100
    obj(pr+'/prompts',{'style':'tech'})
    p=wait(pr)
    assert all(x['image_prompt'] and x['video_prompt'] for x in p['shots'])
    rejected(pr+'/generate',{'shot':1})
    rejected(pr+'/render',{'order':[1,1]})
    obj(pr+'/render',{'order':[1,3,2],'style':'tech'})
    p=wait(pr)
    assert p['render']['order']==[1,3,2] and p['render']['mode']=='源片粗剪'
    assert [x['state'] for x in p['qc']['checks'][:3]]==['通过']*3
    assert any(x['state']=='待复核' for x in p['qc']['checks'])
    srt=req(md+'captions.srt').decode()
    assert srt.index('Pack light')<srt.index('Fold it down')
    assert b'ftyp' in req(md+'master.mp4')[:32]
    print(json.dumps({'shots':len(p['shots']),'order':p['render']['order'],'output':p['qc']['meta'],'cloud_requests':0},ensure_ascii=False))


if __name__=='__main__':
    with TemporaryDirectory(prefix='cutforge-smoke-') as temp:
        os.environ['CUTFORGE_WORKDIR']=temp
        from server import app
        import socket
        with socket.socket() as sock:
            sock.bind(('127.0.0.1',0)); port=sock.getsockname()[1]
        svc=uvicorn.Server(uvicorn.Config(app,log_level='warning',host='127.0.0.1',port=port))
        thread=Thread(target=svc.run, daemon=True); thread.start()
        try:
            for i in range(300):
                if svc.started: break
                time.sleep(.02)
            assert svc.started,'could not start workbench'
            run(f'http://127.0.0.1:{port}')
        finally:
            svc.should_exit=True; thread.join(5)
