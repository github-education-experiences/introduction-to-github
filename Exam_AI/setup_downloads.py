"""Exam_AI one-time asset downloader.

Downloads the two binary payloads that are too large to ship inside the
Exam_AI.zip package:

  1. The official Windows x64 CPU build of llama.cpp  -> engine/
     only llama-cli.exe, llama-server.exe and the *.dll files are kept
  2. A small quantized coder model (about 68 MB)      -> model/coder.gguf

The model is found automatically: if the exact file name is gone (HuggingFace
repositories get renamed and re-uploaded), the script asks the HuggingFace API
which GGUF files that model family actually has and picks the best small one.
It also tries the hf-mirror.com mirror when huggingface.co is unreachable.

Run it once on a machine that has internet (setup.bat does this for you).
Afterwards the whole folder works completely offline.

Usage:  python setup_downloads.py [--force]
"""

import json
import os
import shutil
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENGINE_DIR = os.path.join(BASE_DIR, "engine")
MODEL_DIR = os.path.join(BASE_DIR, "model")
MODEL_PATH = os.path.join(MODEL_DIR, "coder.gguf")

RELEASES_API = "https://api.github.com/repos/ggml-org/llama.cpp/releases"
ASSET_SUFFIX = "bin-win-cpu-x64.zip"

HF_BASE = os.environ.get("EXAM_AI_HF_BASE", "https://huggingface.co").rstrip("/")
HF_MIRROR = os.environ.get("EXAM_AI_HF_MIRROR", "https://hf-mirror.com").rstrip("/")

# A ~1 GB instruction model: big enough to write two useful paragraphs of
# scenario advice, small enough to run on a laptop CPU.  It is NOT part of the
# Moodle zip (the zip stays about 0.15 MB); it lives in model/ next to the app
# and is only used when the notes ask for it.
MODEL_REPO_GUESSES = [
    "Qwen/Qwen2.5-1.5B-Instruct-GGUF",
    "bartowski/Qwen2.5-1.5B-Instruct-GGUF",
    "lmstudio-community/Qwen2.5-1.5B-Instruct-GGUF",
    "bartowski/Llama-3.2-1B-Instruct-GGUF",
]
MODEL_FILE_GUESSES = [
    "qwen2.5-1.5b-instruct-q4_k_m.gguf",
    "Qwen2.5-1.5B-Instruct-Q4_K_M.gguf",
    "Qwen2.5-1.5B-Instruct-Q4_K_M.gguf",
    "Llama-3.2-1B-Instruct-Q4_K_M.gguf",
]
MODEL_SEARCH_TERMS = ["Qwen2.5-1.5B-Instruct-GGUF", "Llama-3.2-1B-Instruct-GGUF"]

KEEP_EXES = ("llama-cli.exe", "llama-server.exe")
MB = 1024 * 1024
MODEL_MIN = 600 * MB
MODEL_MAX = 1300 * MB
MODEL_ACCEPT_MIN = int(float(os.environ.get("EXAM_AI_MODEL_MIN_MB", "300")) * MB)
MODEL_ACCEPT_MAX = int(float(os.environ.get("EXAM_AI_MODEL_MAX_MB", "1600")) * MB)

USER_AGENT = "Exam_AI-setup/1.1 (+offline-exam-assistant)"
FORCE = "--force" in sys.argv[1:]


def log(message):
    print(message, flush=True)


def open_url(url, timeout=60, headers=None):
    request = urllib.request.Request(url, headers={
        "User-Agent": USER_AGENT,
        "Accept": "application/vnd.github+json, */*",
        "Accept-Encoding": "identity",
    })
    if headers:
        request.add_header(**headers)
    return urllib.request.urlopen(request, timeout=timeout)


def read_json(url, timeout=45):
    with open_url(url, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


# --------------------------------------------------------------------------
# download helpers
# --------------------------------------------------------------------------

def download_file(url, destination, attempts=4):
    last_error = None
    for attempt in range(1, attempts + 1):
        part_path = destination + ".part"
        try:
            with open_url(url) as response:
                total = int(response.headers.get("Content-Length") or 0)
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
        except urllib.error.HTTPError as error:
            last_error = error
            if os.path.exists(part_path):
                try:
                    os.remove(part_path)
                except OSError:
                    pass
            if error.code in (401, 403, 404, 410):
                raise RuntimeError("HTTP %d for %s" % (error.code, url))
            log("    attempt %d: HTTP %d, retrying..." % (attempt, error.code))
            time.sleep(2 * attempt)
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


def url_is_live(url):
    try:
        with open_url(url, timeout=40) as response:
            response.read(2048)
            return True, "OK"
    except urllib.error.HTTPError as error:
        return False, "HTTP %d" % error.code
    except Exception as error:  # noqa: BLE001
        return False, str(error)


# --------------------------------------------------------------------------
# engine (this part is already proven to work)
# --------------------------------------------------------------------------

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
    dlls = []
    if os.path.isdir(ENGINE_DIR):
        dlls = [name for name in os.listdir(ENGINE_DIR) if name.lower().endswith(".dll")]
    return os.path.exists(cli) and os.path.exists(server) and len(dlls) > 0


def setup_engine():
    os.makedirs(ENGINE_DIR, exist_ok=True)
    if engine_ready() and not FORCE:
        log("[1/2] engine/ already complete - skipping download.")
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


# --------------------------------------------------------------------------
# model: hardcoded URLs first, then automatic discovery through the HF API
# --------------------------------------------------------------------------

def repo_gguf_files(base, repo_id):
    """Return [(filename, size_bytes_or_0)] for the .gguf files of a model repo."""
    url = "%s/api/models/%s?blobs=true" % (base, urllib.parse.quote(repo_id))
    try:
        data = read_json(url, timeout=45)
    except urllib.error.HTTPError as error:
        if error.code != 404:
            log("      (%s: HTTP %d)" % (repo_id, error.code))
        return []
    except Exception:  # noqa: BLE001
        return []

    files = []
    for sibling in data.get("siblings", []):
        name = sibling.get("rfilename") or sibling.get("path") or ""
        if not name.lower().endswith(".gguf"):
            continue
        if "-of-0000" in name:
            continue
        size = int(sibling.get("size") or 0)
        files.append((name, size))
    return files


def quant_score(name):
    lower = name.lower()
    if "q4_k_m" in lower:
        return 0
    if "q4_k_s" in lower:
        return 1
    if "q4" in lower:
        return 2
    if "iq4" in lower:
        return 3
    if "q5_k_m" in lower:
        return 4
    if "q8_0" in lower:
        return 5
    return 6


def rank_files(files):
    def key(item):
        name, size = item
        if 60 * MB <= size <= 85 * MB:
            size_rank = 0
        elif MODEL_ACCEPT_MIN <= size <= MODEL_ACCEPT_MAX:
            size_rank = 1
        else:
            size_rank = 2
        return (size_rank, quant_score(name), abs(size - 68 * MB))
    return sorted(files, key=key)


def discover_model_urls():
    """Yield (url, label) candidates for the model, best first."""
    tried = set()

    def emit(url, label):
        if url not in tried:
            tried.add(url)
            return (url, label)
        return None

    for base in (HF_BASE, HF_MIRROR):
        for repo in MODEL_REPO_GUESSES:
            for file_name in MODEL_FILE_GUESSES:
                item = emit("%s/%s/resolve/main/%s" % (base, repo, file_name),
                            "%s (%s)" % (file_name, repo))
                if item:
                    yield item

        log("      asking %s which model files exist..." % base)
        repo_ids = list(MODEL_REPO_GUESSES)
        queries = ["%s/api/models?search=%s&limit=100"
                   % (base, urllib.parse.quote(term)) for term in MODEL_SEARCH_TERMS]
        queries.append("%s/api/models?author=tiiuae&limit=500" % base)
        for query in queries:
            try:
                results = read_json(query, timeout=45)
            except Exception:  # noqa: BLE001
                continue
            for entry in results:
                model_id = entry.get("id") or entry.get("modelId") or ""
                if not model_id or model_id in repo_ids:
                    continue
                if query.endswith("limit=500") and "falcon-h1-tiny" not in model_id.lower():
                    continue
                repo_ids.append(model_id)

        gguf_repos = [r for r in repo_ids if "gguf" in r.lower()]
        plain_repos = [r for r in repo_ids if "gguf" not in r.lower()]
        for repo in gguf_repos + plain_repos:
            files = repo_gguf_files(base, repo)
            if not files:
                continue
            ranked = [f for f in rank_files(files)
                      if MODEL_ACCEPT_MIN <= f[1] <= MODEL_ACCEPT_MAX or f[1] == 0]
            if not ranked:
                log("      %s has %d gguf file(s) but none in the usable size range"
                    % (repo, len(files)))
                continue
            log("      %s offers: %s" % (repo, ", ".join(
                "%s (%.1f MB)" % (n, s / MB) if s else n for n, s in ranked[:3])))
            for name, _size in ranked:
                item = emit("%s/%s/resolve/main/%s" % (base, repo, name),
                            "%s (%s)" % (name, repo))
                if item:
                    yield item


def model_size_ok(path):
    if not os.path.exists(path):
        return False
    size = os.path.getsize(path)
    return MODEL_ACCEPT_MIN <= size <= MODEL_ACCEPT_MAX


def bundled_model():
    """Any .gguf already in model/ (this build ships one)."""
    if os.path.isdir(MODEL_DIR):
        for name in sorted(os.listdir(MODEL_DIR)):
            if name.lower().endswith(".gguf"):
                return os.path.join(MODEL_DIR, name)
    return None


def setup_model():
    os.makedirs(MODEL_DIR, exist_ok=True)
    present = bundled_model()
    if present and not FORCE:
        log("[2/2] model already in the package: %s (%.1f MB) - nothing to download."
            % (os.path.basename(present), os.path.getsize(present) / MB))
        return
    if model_size_ok(MODEL_PATH) and not FORCE:
        size = os.path.getsize(MODEL_PATH)
        log("[2/2] model/coder.gguf already present (%.1f MB) - skipping download."
            % (size / MB))
        if not (MODEL_MIN <= size <= MODEL_MAX):
            log("      note: outside the ideal 65-72 MB range, but usable.")
        return

    log("[2/2] Finding a small quantized coder model (about 68 MB)...")
    log("      keep this window open, this is the only big download.")

    errors = []
    for url, label in discover_model_urls():
        log("      checking %s" % label)
        live, status = url_is_live(url)
        if not live:
            log("        not available (%s), trying the next one" % status)
            errors.append("%s -> %s" % (url, status))
            continue
        log("        downloading from %s" % url)
        try:
            download_file(url, MODEL_PATH, attempts=3)
        except Exception as error:  # noqa: BLE001
            log("        failed: %s" % error)
            errors.append("%s -> %s" % (url, error))
            continue
        size = os.path.getsize(MODEL_PATH)
        if not model_size_ok(MODEL_PATH):
            log("        downloaded %.1f MB, outside the usable range, discarding"
                % (size / MB))
            os.remove(MODEL_PATH)
            errors.append("%s -> bad size %.1f MB" % (url, size / MB))
            continue
        log("      model size: %.2f MB" % (size / MB))
        if not (MODEL_MIN <= size <= MODEL_MAX):
            log("      note: outside the ideal 65-72 MB range, but usable.")
        if size > 80 * MB:
            log("      note: the model stays OUT of Exam_AI.zip, the zip stays small.")
        log("      model ready.")
        return

    raise RuntimeError(
        "could not download any model file. Tried %d location(s).\n"
        "  Last errors:\n%s\n"
        "  Manual fix: open https://huggingface.co/models?search=Falcon-H1-Tiny-Coder\n"
        "  open the GGUF repository, download the Q4_K_M .gguf file, rename it to\n"
        "  coder.gguf and put it in the model folder of this package."
        % (len(errors), "\n".join("    " + e for e in errors[-5:]))
    )


# --------------------------------------------------------------------------
# report
# --------------------------------------------------------------------------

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
    log("Next: start.bat uses it, make_zip.bat packs Exam_AI.zip for Moodle.")


def preflight():
    if sys.version_info < (3, 8):
        log("This needs Python 3.8 or newer, you have %d.%d."
            % sys.version_info[:2])
        return False
    free = shutil.disk_usage(BASE_DIR).free
    if free < 3000 * MB:
        log("Only %.0f MB free on this drive; about 3 GB is needed for the model."
            % (free / MB))
        return False
    return True


def main():
    log("=== Exam_AI asset setup (one time, needs internet) ===")
    log("")
    if not preflight():
        return 1
    try:
        setup_engine()
        setup_model()
    except urllib.error.URLError as error:
        log("")
        log("NETWORK ERROR: %s" % error)
        log("Check the internet connection (or firewall/proxy) and run setup.bat again.")
        return 1
    except Exception as error:  # noqa: BLE001
        log("")
        log("SETUP FAILED: %s" % error)
        if "permission" in str(error).lower():
            log("Hint: antivirus or Controlled Folder Access is blocking writes.")
            log("Move the Exam_AI folder to  C:\\Exam_AI  and run setup.bat again.")
        log("Run setup.bat again. For the engine you can also download")
        log("llama.cpp's %s by hand." % ASSET_SUFFIX)
        return 1
    report()
    return 0


if __name__ == "__main__":
    sys.exit(main())
