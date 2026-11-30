"""Exam_AI one-time asset downloader.

Downloads the two binary payloads that are too large to ship inside the
Exam_AI.zip package:

  1. The official Windows x64 CPU build of llama.cpp  -> engine/
     only llama-cli.exe, llama-server.exe and the *.dll files are kept
  2. Falcon-H1-Tiny-Coder-90M Q4_K_M quantized model  -> model/coder.gguf

Run it once on a machine that has internet (setup.bat does this for you).
Afterwards the whole folder works completely offline in the exam hall.

Usage:  python setup_downloads.py [--force]
"""

import json
import os
import shutil
import sys
import tempfile
import time
import urllib.error
import urllib.request
import zipfile

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENGINE_DIR = os.path.join(BASE_DIR, "engine")
MODEL_DIR = os.path.join(BASE_DIR, "model")
MODEL_PATH = os.path.join(MODEL_DIR, "coder.gguf")

RELEASES_API = "https://api.github.com/repos/ggml-org/llama.cpp/releases"
ASSET_SUFFIX = "bin-win-cpu-x64.zip"
MODEL_URL = ("https://huggingface.co/tiiuae/Falcon-H1-Tiny-Coder-90M-GGUF/"
             "resolve/main/Falcon-H1-Tiny-Coder-90M-Q4_K_M.gguf")

KEEP_EXES = ("llama-cli.exe", "llama-server.exe")
MB = 1024 * 1024
MODEL_MIN = 65 * MB
MODEL_MAX = 72 * MB

USER_AGENT = "Exam_AI-setup/1.0 (+offline-exam-assistant)"
FORCE = "--force" in sys.argv[1:]


def log(message):
    print(message, flush=True)


def open_url(url, timeout=60):
    request = urllib.request.Request(url, headers={
        "User-Agent": USER_AGENT,
        "Accept": "application/vnd.github+json, */*",
    })
    return urllib.request.urlopen(request, timeout=timeout)


def read_json(url):
    with open_url(url) as response:
        return json.loads(response.read().decode("utf-8"))


def download_file(url, destination, expected_size=None):
    last_error = None
    for attempt in range(1, 4):
        part_path = destination + ".part"
        try:
            with open_url(url) as response:
                total = int(response.headers.get("Content-Length") or 0)
                if not total and expected_size:
                    total = expected_size
                received = 0
                next_report = 10
                with open(part_path, "wb") as handle:
                    while True:
                        chunk = response.read(256 * 1024)
                        if not chunk:
                            break
                        handle.write(chunk)
                        received += len(chunk)
                        if total:
                            percent = int(received * 100 / total)
                            if percent >= next_report:
                                log("    %3d%%  %6.1f MB / %6.1f MB"
                                    % (percent, received / MB, total / MB))
                                next_report = percent + 10
            if total and received < total * 0.99:
                raise IOError("incomplete download (%d of %d bytes)" % (received, total))
            os.replace(part_path, destination)
            return received
        except Exception as error:  # noqa: BLE001 - retry any transport problem
            last_error = error
            if os.path.exists(part_path):
                try:
                    os.remove(part_path)
                except OSError:
                    pass
            log("    attempt %d failed: %s" % (attempt, error))
            time.sleep(2 * attempt)
    raise RuntimeError("could not download %s: %s" % (url, last_error))


def find_engine_asset():
    log("[1/2] Looking up the latest llama.cpp Windows CPU release...")
    try:
        latest = read_json(RELEASES_API + "/latest")
        for asset in latest.get("assets", []):
            if asset["name"].endswith(ASSET_SUFFIX):
                log("      using release %s -> %s"
                    % (latest.get("tag_name", "?"), asset["name"]))
                return asset["name"], asset["browser_download_url"]
    except Exception as error:  # noqa: BLE001
        log("      latest release lookup failed: %s" % error)

    log("      latest release has no Windows CPU asset, scanning older releases...")
    releases = read_json(RELEASES_API + "?per_page=40")
    for release in releases:
        for asset in release.get("assets", []):
            if asset["name"].endswith(ASSET_SUFFIX):
                log("      using release %s -> %s"
                    % (release.get("tag_name", "?"), asset["name"]))
                return asset["name"], asset["browser_download_url"]
    raise RuntimeError(
        "no asset ending in %s was found in the last 40 llama.cpp releases"
        % ASSET_SUFFIX
    )


def engine_ready():
    cli = os.path.join(ENGINE_DIR, "llama-cli.exe")
    server = os.path.join(ENGINE_DIR, "llama-server.exe")
    dlls = [name for name in os.listdir(ENGINE_DIR) if name.lower().endswith(".dll")]
    return os.path.exists(cli) and os.path.exists(server) and len(dlls) > 0


def setup_engine():
    os.makedirs(ENGINE_DIR, exist_ok=True)
    if engine_ready() and not FORCE:
        log("[1/2] engine/ already populated - skipping download.")
        return
    asset_name, asset_url = find_engine_asset()
    with tempfile.TemporaryDirectory() as temp_dir:
        archive_path = os.path.join(temp_dir, asset_name)
        log("      downloading %s ..." % asset_name)
        download_file(asset_url, archive_path)

        log("      extracting only llama-cli.exe, llama-server.exe and *.dll ...")
        copied = 0
        with zipfile.ZipFile(archive_path) as archive:
            for member in archive.infolist():
                if member.is_dir():
                    continue
                base_name = os.path.basename(member.filename)
                lower = base_name.lower()
                keep = lower in KEEP_EXES or lower.endswith(".dll")
                if not keep:
                    continue
                target = os.path.join(ENGINE_DIR, base_name)
                with archive.open(member) as source, open(target, "wb") as out_file:
                    shutil.copyfileobj(source, out_file)
                copied += 1
        log("      copied %d files into engine/" % copied)

    for name in os.listdir(ENGINE_DIR):
        full_path = os.path.join(ENGINE_DIR, name)
        lower = name.lower()
        if lower.endswith(".exe") and lower not in KEEP_EXES:
            os.remove(full_path)
            log("      removed unused executable %s" % name)
        if lower.endswith(".zip"):
            os.remove(full_path)

    if not engine_ready():
        raise RuntimeError("engine/ is still incomplete after extraction")
    log("      engine ready.")


def model_ready():
    if not os.path.exists(MODEL_PATH):
        return False
    size = os.path.getsize(MODEL_PATH)
    return MODEL_MIN <= size <= MODEL_MAX


def setup_model():
    os.makedirs(MODEL_DIR, exist_ok=True)
    if model_ready() and not FORCE:
        log("[2/2] model/coder.gguf already present - skipping download.")
        return
    log("[2/2] Downloading Falcon-H1-Tiny-Coder-90M Q4_K_M (about 68 MB)...")
    log("      this is the only large file, keep the window open.")
    download_file(MODEL_URL, MODEL_PATH)
    size = os.path.getsize(MODEL_PATH)
    log("      model size: %.2f MB" % (size / MB))
    if not (MODEL_MIN <= size <= MODEL_MAX):
        raise RuntimeError(
            "model size %.2f MB is outside the expected 65-72 MB range"
            % (size / MB)
        )
    log("      model ready.")


def report():
    engine_files = sorted(os.listdir(ENGINE_DIR)) if os.path.isdir(ENGINE_DIR) else []
    engine_bytes = sum(os.path.getsize(os.path.join(ENGINE_DIR, name))
                       for name in engine_files)
    model_bytes = os.path.getsize(MODEL_PATH) if os.path.exists(MODEL_PATH) else 0
    log("")
    log("=== SETUP SUMMARY ===")
    log("engine files : %d (%.1f MB)" % (len(engine_files), engine_bytes / MB))
    log("model file   : %.1f MB" % (model_bytes / MB))
    log("total        : %.1f MB" % ((engine_bytes + model_bytes) / MB))
    log("")
    log("Now double-click start.bat to use the offline exam assistant.")


def main():
    log("=== Exam_AI asset setup (one time, needs internet) ===")
    log("")
    try:
        setup_engine()
        setup_model()
    except urllib.error.URLError as error:
        log("")
        log("NETWORK ERROR: %s" % error)
        log("Check the internet connection (or any firewall/proxy) and run setup.bat again.")
        return 1
    except Exception as error:  # noqa: BLE001
        log("")
        log("SETUP FAILED: %s" % error)
        log("Run setup.bat again. If it keeps failing, download the two files manually:")
        log("  engine : https://github.com/ggml-org/llama.cpp/releases  (%s)" % ASSET_SUFFIX)
        log("  model  : %s" % MODEL_URL)
        return 1
    report()
    return 0


if __name__ == "__main__":
    sys.exit(main())
