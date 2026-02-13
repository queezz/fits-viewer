# fits_viewer

## Installation

Install the package:

```bash
pip install fits-viewer
```

## Usage (CLI)

Run the interactive viewer from the command line:

```bash
fits-viewer path/to/file.fits --lo 1 --hi 99 --win 1200x800
```

### Options

| Option | Description | Default |
|--------|-------------|---------|
| `--lo` | Low percentile for initial contrast | 1.0 |
| `--hi` | High percentile for initial contrast | 99.0 |
| `--equal` | Lock aspect ratio to equal | — |
| `--win WxH` | Initial window size in pixels (e.g., `1200x800`) | — |

![](./assets/fits-viewer.png)

## Virtual Environment (Required)

We install fits-viewer into a dedicated virtual environment.

We use a virtual environment to isolate dependencies and avoid breaking system Python. This keeps your OS clean and prevents version conflicts.

### Create venv

**Linux / macOS / Raspberry Pi:**

```bash
python3 -m venv ~/.venvs/fits-viewer
```

**Windows PowerShell:**

```powershell
python -m venv "$HOME/.venvs/fits-viewer"
```

### Activate venv

**Linux / macOS / Raspberry Pi:**

```bash
source ~/.venvs/fits-viewer/bin/activate
```

**Windows PowerShell:**

```powershell
& $env:USERPROFILE\.venvs\fits-viewer\Scripts\Activate.ps1
```

After activation you should see `(fits-viewer)` in your terminal prompt.

### Install fits-viewer (inside activated venv)

```bash
pip install fits-viewer
```

### Quick Run (after activation)

```bash
fits-viewer path/to/file.fits
```

### Remove venv (only if needed)

**Linux/macOS:**

```bash
rm -rf ~/.venvs/fits-viewer
```

**Windows PowerShell:**

```powershell
Remove-Item -Recurse -Force $env:USERPROFILE\.venvs\fits-viewer
```
