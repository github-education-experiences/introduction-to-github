"""Build Exam_AI.zip (the Moodle upload) from this folder.

Run it after setup.bat has populated engine/ and model/. It writes the zip
NEXT TO this folder, so the archive never contains itself, and it skips
scratch files (matched_reference.txt, ai_output.txt, old zips, caches).

Usage:
    python make_zip.py               -> ../Exam_AI.zip
    python make_zip.py D:\\out.zip    -> custom destination
"""

import os
import sys
import zipfile

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FOLDER_NAME = os.path.basename(BASE_DIR.rstrip("\\/"))
DEFAULT_OUT = os.path.join(os.path.dirname(BASE_DIR), FOLDER_NAME + ".zip")

SKIP_FILES = {"matched_reference.txt", "ai_output.txt"}
SKIP_DIRS = {"__pycache__", ".pytest_cache", "answers"}
SKIP_EXTENSIONS = (".zip", ".part", ".pyc")

MB = 1024 * 1024
LIMIT = 98 * MB


def payload_bytes():
    engine_dir = os.path.join(BASE_DIR, "engine")
    model_path = ""
    model_dir = os.path.join(BASE_DIR, "model")
    if os.path.isdir(model_dir):
        for name in sorted(os.listdir(model_dir)):
            if name.lower().endswith(".gguf"):
                model_path = os.path.join(model_dir, name)
                break
    engine = 0
    if os.path.isdir(engine_dir):
        for name in os.listdir(engine_dir):
            path = os.path.join(engine_dir, name)
            if os.path.isfile(path):
                engine += os.path.getsize(path)
    model = os.path.getsize(model_path) if model_path and os.path.exists(model_path) else 0
    return engine, model


def include(relative_path, drop_server=False, drop_model=False, drop_engine=False):
    parts = relative_path.split(os.sep)
    if drop_model and parts[0] == "model":
        return False
    if drop_engine and parts[0] == "engine":
        return False
    if any(part in SKIP_DIRS for part in parts):
        return False
    name = parts[-1]
    if name in SKIP_FILES:
        return False
    if drop_server and name.lower() == "llama-server.exe":
        return False
    return not name.lower().endswith(SKIP_EXTENSIONS)


def build(out_path, drop_server, drop_model=False, drop_engine=False):
    if os.path.exists(out_path):
        os.remove(out_path)
    added = 0
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for root, dirs, files in os.walk(BASE_DIR):
            dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
            relative_root = os.path.relpath(root, BASE_DIR)
            if relative_root == ".":
                relative_root = ""
            if relative_root and include(relative_root, drop_model=drop_model,
                                         drop_engine=drop_engine):
                archive.write(root, os.path.join(FOLDER_NAME, relative_root))
            for name in sorted(files):
                relative = os.path.join(relative_root, name) if relative_root else name
                if not include(relative, drop_server, drop_model, drop_engine):
                    continue
                archive.write(os.path.join(root, name), os.path.join(FOLDER_NAME, relative))
                added += 1
    return added, os.path.getsize(out_path)


def main():
    positional = [item for item in sys.argv[1:] if not item.startswith("-")]
    out_path = positional[0] if positional else DEFAULT_OUT
    out_path = os.path.abspath(out_path)

    engine_size, model_size = payload_bytes()
    missing = []
    if not os.path.exists(os.path.join(BASE_DIR, "solve.py")):
        missing.append("solve.py")
    if not os.path.isdir(os.path.join(BASE_DIR, "vault")):
        missing.append("vault/")

    if missing:
        print("WARNING: this folder is missing core parts:")
        for item in missing:
            print("   - " + item)
        print("")
    elif engine_size == 0 and model_size == 0:
        print("Note: the optional AI engine/model are not installed.")
        print("      That is fine - solve.py answers without any AI.")
        print("")

    drop_model = "--no-model" in sys.argv
    drop_engine = "--no-engine" in sys.argv

    print("Packing %s ..." % FOLDER_NAME)
    added, size = build(out_path, drop_server=False, drop_model=drop_model,
                        drop_engine=drop_engine)
    dropped = []
    # the Moodle file must stay under 100 MB whatever the folder contains:
    # drop the optional parts, biggest and most replaceable first
    if size >= LIMIT and not drop_engine:
        drop_engine = True
        added, size = build(out_path, drop_server=False, drop_model=drop_model,
                            drop_engine=True)
        dropped.append("engine/ (setup.bat downloads it again)")
    if size >= LIMIT and not drop_model:
        drop_model = True
        added, size = build(out_path, drop_server=False, drop_model=True,
                            drop_engine=drop_engine)
        dropped.append("model/ (delete it and run setup.bat to keep it outside the zip)")
    if size >= LIMIT:
        added, size = build(out_path, drop_server=True, drop_model=True,
                            drop_engine=True)
        dropped.append("llama-server.exe")

    print("")
    print("=== RESULT ===")
    print("files packed : %d" % added)
    print("engine bytes : %.1f MB" % (engine_size / MB))
    print("model bytes  : %.1f MB" % (model_size / MB))
    print("zip location : %s" % out_path)
    print("zip size     : %.2f MB" % (size / MB))
    for item in dropped:
        print("left out     : %s" % item)
    if size >= LIMIT:
        print("PROBLEM: zip is 98 MB or larger even after dropping extras.")
        return 1
    if missing:
        print("Status       : INCOMPLETE (core files missing)")
        return 2
    print("Status       : COMPLETE package, ready for Moodle Private files")
    print("               (%s; the AI engine is added by setup.bat)"
          % ("app only, no model" if drop_model else "app + model inside"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
