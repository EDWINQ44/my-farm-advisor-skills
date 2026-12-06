# Build a grower dashboard

Use Python 3.10+ and install the packages in `requirements.txt`. Run from the repository root.

```bash
DASH=my-farm-advisor/eda/row-crop-dashboard
python -m pip install -r "$DASH/requirements.txt"
python "$DASH/build.py" --producer IA \
  --output "${DATA_PIPELINE_DATA_ROOT:?Set the runtime root}/data-pipeline/growers/ia-story-grower/derived/row-crop-dashboard/index.html"
```

The input defaults to the reviewed Assignment 2 example output. For an equivalent course export, pass `--inputs /path/to/output` containing the same tables and the matching three-panel map. Select IA, IL or NE from the course sample and choose the corresponding grower's output directory. The generator includes every field in the selected producer's inventory, verifies unique keys and weather coverage, and embeds the available Assignment 3 figures for matching field IDs and years. Currently these satellite figures cover ia-r1. Open the generated file directly in a browser. Hover for values and use the year selector to inspect field evidence. HTML and runtime inputs belong outside Git.
