from pathlib import Path
import shutil

def on_post_build(config):
    docs_dir = Path(config["docs_dir"])
    site_dir = Path(config["site_dir"])

    source = docs_dir / "qc"
    destination = site_dir / "qc"

    if source.exists():
        shutil.copytree(source, destination, dirs_exist_ok=True)
        print(f"QC dashboard copied to {destination}")
    else:
        print("QC dashboard directory not found.")
