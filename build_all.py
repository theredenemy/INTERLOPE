import os
import os
import sys
import shutil
import time
import subprocess
import pathlib
games = ['hl2', 'portal']
platform = sys.platform
maindir = os.getcwd()
MSVC_VERSION = "msvc 15.9"
out_dir = os.path.join(maindir, "out_build")

if "--archive" in sys.argv:
    archive_files = True
# Clean Up Out Dir
if os.path.isdir(out_dir):
    shutil.rmtree(out_dir)
os.makedirs(out_dir)
if platform is "linux":
    print("Setup Opus")
    # TODO: PUT CODE HERE
for game in games:
    # config build
    print("configure : ", game)
    cmd_p = [sys.executable, "waf", "configure", "-T", "release", f"--msvc_version={MSVC_VERSION}", f"--prefix={os.path.join(out_dir, game)}", f'--build-games={game}', "--enable-opus"]
    if "--32bits" in sys.argv:
        cmd_p.append("--32bits")
    
    print(" ".join(cmd_p))
    cmd = subprocess.Popen(cmd_p, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    while True:
        
        line = cmd.stdout.readline()

        if line:
            print(line, end="", flush=True)
        elif cmd.poll() is not None:
            break

    print(cmd.returncode)
    cmd.stdout.close()
    if not cmd.returncode == 0:
        print("Failed Config")
        print(cmd.stderr.readlines())
        sys.exit(1)

    # build
    print("build : ", game)
    
    cmd_p = [sys.executable, "waf", "build", "-p", "-v"]
    print(" ".join(cmd_p))
    cmd = subprocess.Popen(cmd_p, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    while True:
    
        line = cmd.stdout.readline()
    
        if line:
            print(line, end="", flush=True)
        elif cmd.poll() is not None:
            break
    
    print(cmd.returncode)
    cmd.stdout.close()
    if not cmd.returncode == 0:
        print("Failed Build")
        print(cmd.stderr.readlines())
        sys.exit(1)
    # Install
    print("Install : ", game)
    cmd_p = [sys.executable, "waf", "install"]
    print(" ".join(cmd_p))
    cmd = subprocess.Popen(cmd_p, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    while True:
    
        line = cmd.stdout.readline()
    
        if line:
            print(line, end="", flush=True)
        elif cmd.poll() is not None:
            break
    
    print(cmd.returncode)
    cmd.stdout.close()
    if not cmd.returncode == 0:
        print("Failed Install")
        print(cmd.stderr.readlines())
        sys.exit(1)

if archive_files == True:
    if platform == 'win32':
        archive_dir = os.path.join(maindir, "INTERLOPE_WIN32")
        print(f"Packing Archive : {archive_dir}")
        if os.path.isdir(archive_dir):
            shutil.rmtree(archive_dir)
        os.mkdir(archive_dir)
        shutil.copytree(out_dir, os.path.join(archive_dir, "INTERLOPE_WIN32"))
        shutil.copyfile(os.path.join(maindir, "readme.txt"), os.path.join(archive_dir, "readme.txt"))
        shutil.make_archive(base_name="INTERLOPE_WIN32", format="zip", root_dir=archive_dir)
    elif platform == "linux":
        archive_dir = os.path.join(maindir, "INTERLOPE_LINUX")
        print(f"Packing Archive : {archive_dir}")
        if os.path.isdir(archive_dir):
            shutil.rmtree(archive_dir)
        os.mkdir(archive_dir)
        shutil.copytree(out_dir, os.path.join(archive_dir, "INTERLOPE_LINUX"))
        shutil.copyfile(os.path.join(maindir, "readme.txt"), os.path.join(archive_dir, "readme.txt"))
        shutil.make_archive(base_name="INTERLOPE_LINUX", format="gztar", root_dir=archive_dir)