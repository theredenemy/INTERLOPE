import os
import sys
import shutil
import subprocess
games = ['hl2', 'portal']
platform = sys.platform
maindir = os.getcwd()
bulid_log_file = "bulid_all.log"
MSVC_VERSION = "msvc 15.9"
out_dir = os.path.join(maindir, "out_build")
log_file = open(os.path.join(maindir, bulid_log_file), 'w', encoding='utf-8', errors="ignore")
def log(*args, sep=' ', end='\n', flush=True):
    global log_file
    msg_list = []
    for arg in args:
        msg_list.append(str(arg))
    msg = sep.join(msg_list)
    print(msg, end=end, flush=flush)
    log_file.write(msg)

if "--archive" in sys.argv:
    archive_files = True
# Clean Up Out Dir
if os.path.isdir(out_dir):
    shutil.rmtree(out_dir)
os.makedirs(out_dir)
if platform == "linux":
    log("Setup Opus")
    # TODO: PUT CODE HERE

for game in games:
    # config build
    log("configure : ", game)
    cmd_p = [sys.executable, "waf", "configure", "-T", "release", f"--msvc_version={MSVC_VERSION}", f"--prefix={os.path.join(out_dir, game)}", f'--build-games={game}', "--enable-opus"]
    if "--32bits" in sys.argv:
        cmd_p.append("--32bits")
    
    log(" ".join(cmd_p))
    cmd = subprocess.Popen(cmd_p, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    while True:
        
        line = cmd.stdout.readline()

        if line:
            log(line, end="", flush=True)
        elif cmd.poll() is not None:
            break

    log(cmd.returncode)
    cmd.stdout.close()
    if not cmd.returncode == 0:
        log("Failed Config")
        err = '\n'.join(cmd.stderr.readlines())
        log(err)
        log_file.close()
        sys.exit(1)

    # build
    log("build : ", game)
    
    cmd_p = [sys.executable, "waf", "build", "-p", "-v"]
    log(" ".join(cmd_p))
    cmd = subprocess.Popen(cmd_p, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    while True:
    
        line = cmd.stdout.readline()
    
        if line:
            log(line, end="", flush=True)
        elif cmd.poll() is not None:
            break
    
    log(cmd.returncode)
    cmd.stdout.close()
    if not cmd.returncode == 0:
        log("Failed Build")
        err = '\n'.join(cmd.stderr.readlines())
        log(err)
        log_file.close()
        sys.exit(1)
    # Install
    log("Install : ", game)
    cmd_p = [sys.executable, "waf", "install"]
    log(" ".join(cmd_p))
    cmd = subprocess.Popen(cmd_p, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    while True:
    
        line = cmd.stdout.readline()
    
        if line:
            log(line, end="", flush=True)
        elif cmd.poll() is not None:
            break
    
    log(cmd.returncode)
    cmd.stdout.close()
    if not cmd.returncode == 0:
        log("Failed Install")
        err = '\n'.join(cmd.stderr.readlines())
        log(err)
        log_file.close()
        sys.exit(1)

if archive_files == True:
    if platform == 'win32':
        if "--32bits" in sys.argv:
            archive_name = "INTERLOPE_WIN32"
        else:
            archive_name = "INTERLOPE_WIN32_X64"
        archive_dir = os.path.join(maindir, archive_name)
        log(f"Packing Archive : {archive_dir}")
        if os.path.isdir(archive_dir):
            shutil.rmtree(archive_dir)
        os.mkdir(archive_dir)
        shutil.copytree(out_dir, os.path.join(archive_dir, archive_name))
        shutil.copyfile(os.path.join(maindir, "readme.txt"), os.path.join(archive_dir, "readme.txt"))
        shutil.make_archive(base_name=archive_name, format="zip", root_dir=archive_dir)
    elif platform == "linux":
        if "--32bits" in sys.argv:
            archive_name = "INTERLOPE_LINUX"
        else:
            archive_name = "INTERLOPE_LINUX_X64"
        archive_dir = os.path.join(maindir, archive_name)
        log(f"Packing Archive : {archive_dir}")
        if os.path.isdir(archive_dir):
            shutil.rmtree(archive_dir)
        os.mkdir(archive_dir)
        shutil.copytree(out_dir, os.path.join(archive_dir, archive_name))
        shutil.copyfile(os.path.join(maindir, "readme.txt"), os.path.join(archive_dir, "readme.txt"))
        shutil.make_archive(base_name=archive_name, format="gztar", root_dir=archive_dir)
log("Done")
log_file.close()