#!/usr/bin/env python3
"""Print an http://127.0.0.1 URL that serves a local file to T3 Code's in-app browser.

Reuses any running `python3 -m http.server` whose folder contains the file;
otherwise starts one at the file's project root (git root, else the file's folder).
The server is detached, so it outlives the agent turn and the thread.
"""
import os, socket, subprocess, sys, time, urllib.parse, urllib.request

BASE_PORT = 8765


def project_root(path):
    try:
        out = subprocess.run(["git", "-C", os.path.dirname(path), "rev-parse", "--show-toplevel"],
                             capture_output=True, text=True, check=True).stdout.strip()
        if out:
            return os.path.realpath(out)
    except (subprocess.CalledProcessError, FileNotFoundError):
        pass
    return os.path.dirname(path)


def running_servers():
    """Yield (port, served_root) for local python http.server processes."""
    try:
        out = subprocess.run(["lsof", "-nP", "-iTCP", "-sTCP:LISTEN", "-Fpn"],
                             capture_output=True, text=True).stdout
    except FileNotFoundError:
        return
    pid = None
    for line in out.splitlines():
        if line.startswith("p"):
            pid = line[1:]
        elif line.startswith("n") and pid:
            host, _, port = line[1:].rpartition(":")
            if host not in ("127.0.0.1", "*", "[::1]", "localhost") or not port.isdigit():
                continue
            args = subprocess.run(["ps", "-o", "args=", "-p", pid], capture_output=True, text=True).stdout.split()
            if "http.server" not in args:
                continue
            root = None
            for flag in ("--directory", "-d"):
                if flag in args and args.index(flag) + 1 < len(args):
                    root = args[args.index(flag) + 1]
            if root is None:
                cwd = subprocess.run(["lsof", "-a", "-p", pid, "-d", "cwd", "-Fn"],
                                     capture_output=True, text=True).stdout.splitlines()
                root = next((l[1:] for l in cwd if l.startswith("n")), None)
            if root:
                yield int(port), os.path.realpath(root)


def port_free(port):
    with socket.socket() as s:
        return s.connect_ex(("127.0.0.1", port)) != 0


def url_for(port, root, path):
    rel = os.path.relpath(path, root)
    return f"http://127.0.0.1:{port}/" + urllib.parse.quote(rel.replace(os.sep, "/"))


def fresh(url):
    """Add a changing query so the in-app browser loads the page fresh.
    Reopening an identical URL only switches to the tab and keeps its cached copy."""
    return f"{url}?v={int(time.time() * 1000)}"


def reachable(url):
    try:
        with urllib.request.urlopen(url, timeout=2) as r:
            return r.status == 200
    except Exception:
        return False


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: iab_url.py <local file path>")
    path = os.path.realpath(sys.argv[1])
    if not os.path.isfile(path):
        sys.exit(f"not a file: {path}")

    # Reuse the most specific running server that contains the file.
    matches = [(p, r) for p, r in running_servers() if path.startswith(r.rstrip(os.sep) + os.sep)]
    for port, root in sorted(matches, key=lambda m: -len(m[1])):
        url = url_for(port, root, path)
        if reachable(url):
            print(fresh(url))
            return

    root = project_root(path)
    port = next(p for p in range(BASE_PORT, BASE_PORT + 200) if port_free(p))
    log = open(os.path.join("/tmp", f"iab-server-{port}.log"), "ab")
    subprocess.Popen([sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1", "--directory", root],
                     cwd=root, stdout=log, stderr=log, stdin=subprocess.DEVNULL, start_new_session=True)
    url = url_for(port, root, path)
    for _ in range(50):
        if reachable(url):
            print(fresh(url))
            return
        time.sleep(0.1)
    sys.exit(f"server on port {port} did not answer; see /tmp/iab-server-{port}.log")


if __name__ == "__main__":
    main()
