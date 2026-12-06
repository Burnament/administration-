"""Fixed in-container native process measurement; not an arbitrary command runner."""
import hashlib
import json
import os
import platform
from pathlib import Path
import signal
import subprocess
import sys
import time


def main():
    limit=int(sys.argv[1]);start=time.monotonic();timed_out=False
    if not 60<=limit<=4*86400:raise ValueError('Invalid wall limit')
    executable=Path('/opt/farsite/src/TestFARSITE')
    child=subprocess.Popen([str(executable),'/outputs/run.txt'],start_new_session=True)
    while True:
        pid,status,usage=os.wait4(child.pid,os.WNOHANG)
        if pid:break
        if time.monotonic()-start>limit:
            os.killpg(child.pid,signal.SIGKILL);timed_out=True;_,status,usage=os.wait4(child.pid,0);break
        time.sleep(.25)
    code=os.waitstatus_to_exitcode(status)
    child.returncode=code
    record={'status':'completed' if code==0 and not timed_out else 'failed','exit_code':code,'timed_out':timed_out,'wall_seconds':time.monotonic()-start,'cpu_seconds':usage.ru_utime+usage.ru_stime,'peak_process_rss_bytes':usage.ru_maxrss*1024,'scope':'native Linux process tree; excludes host preparation, image build and transport','architecture':platform.machine(),'os':platform.system(),'executable_sha256':hashlib.sha256(executable.read_bytes()).hexdigest(),'engine_source_file_sha256':hashlib.sha256(Path('/opt/farsite/src/Farsite5.cpp').read_bytes()).hexdigest()}
    Path('/outputs/native-process.json').write_text(json.dumps(record,indent=2)+'\n');return 0 if record['status']=='completed' else 1


if __name__=='__main__':raise SystemExit(main())
