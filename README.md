# fits_viewer

## Usage (CLI)

Run the interactive viewer from the command line after installing the package:

```bash
fits-viewer path/to/file.fits --lo 1 --hi 99 --win 1200x800
```

Options:
- `--lo` / `--hi`: low/high percentiles for initial contrast (defaults: 1 / 99)
- `--equal`: lock aspect ratio to equal
- `--win`: initial window size in pixels `WxH` (e.g. `1200x800`)

![](./assets/fits-viewer.png)



