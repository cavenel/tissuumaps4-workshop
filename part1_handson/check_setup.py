"""Run before the workshop:  pixi run check"""
import platform
import shutil
import subprocess
import sys
import urllib.request
import warnings
from importlib.metadata import version

warnings.filterwarnings("ignore")
REPAIR = (
    "\nClose all notebooks and terminals that use this folder, then run:  pixi install"
    "\nIf it still fails, delete the hidden folder .pixi and run that command again."
)

print(f"System           {platform.system()} {platform.machine()}, Python {platform.python_version()}")
try:
    for package in ["spatialdata", "spatialdata-io", "scanpy", "igraph", "anndata", "zarr", "jupyterlab"]:
        print(f"{package:<16} {version(package)}")
    print("Importing the libraries (slow the first time)...")
    import scanpy  # noqa: F401
    import spatialdata_io  # noqa: F401
except ImportError as error:
    sys.exit(f"PROBLEM: the installation is incomplete ({error}).{REPAIR}")

# the same command as `pixi run lab`, without opening anything
jupyter = shutil.which("jupyter")
if jupyter is None or subprocess.run([jupyter, "lab", "--version"], capture_output=True).returncode != 0:
    sys.exit(f"PROBLEM: JupyterLab cannot start.{REPAIR}")
print("JupyterLab       starts")

url = "https://cf.10xgenomics.com/samples/xenium/2.0.0/Xenium_V1_human_Breast_2fov/Xenium_V1_human_Breast_2fov_outs.zip"
try:
    request = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
    urllib.request.urlopen(request, timeout=20)
    print("Data server      reachable")
except OSError as error:
    sys.exit(f"PROBLEM: the data server cannot be reached ({error}). Check your internet connection.")

print("\nALL GOOD. You are ready for the workshop. Please also install Chrome or Edge if you have neither.")
