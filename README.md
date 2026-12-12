# ShapeMix ATAC

ShapeMix estimates the mix of cell types in spatial ATAC data. The question behind the project is whether fragment lengths help tell cell types apart when peak counts alone are similar.

The model starts with reference cells whose types are known. It uses a negative binomial distribution for peak counts, a multinomial distribution for the split into fragment-length bins, and a Gamma prior for cell-type abundance. PyTorch finds a maximum a posteriori (MAP) estimate, trying a few starting points.

## Running it

Requires Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[test]"
python examples/toy_fit.py
pytest
```

Start with `examples/toy_fit.py`. It makes up two cell types with the same peak counts but different fragment lengths, then prints the estimated and expected proportions. It's a small check of the idea, not a real dataset.

If you only need the model, `pip install .` is enough. For AnnData input, use `pip install ".[anndata]"`. Running on CUDA also needs a compatible GPU and PyTorch installation.

## Using your own data

Import the functions from `shapemix_atac`. Counts need to be prepared first; this code doesn't align fragments or call peaks.

- `estimate_reference_signatures_from_array` takes **cells × peaks × bins** counts, cell labels, unique barcodes, and ordered cell types and peak IDs. It estimates accessibility, bin probabilities, and dispersion using two folds of reference cells.
- `estimate_reference_signatures_from_layers` does the same thing with one **cells × peaks** matrix per bin. These can be sparse or dense, but their order matters.
- `estimate_reference_signatures` reads the reference from AnnData instead.
- `fit_shapemix_map` takes **spots × peaks × bins** counts (or ordered sparse bin layers) and `signatures=reference_signatures`. You can also pass `A` (types × peaks), `omega` (types × peaks × bins), and `phi_ref` directly. Set both `outer_split_seed` and `inner_mixture_seed` when calling it.

Keep peaks and bins in the same order in the reference and spatial data. Counts must be finite, nonnegative whole numbers. The default bins are <100 bp, 100–249 bp, and ≥250 bp, called short, mono, and long. If you use different bins, pass the matching names and layer order too.

The result has `proportions` and `abundance` arrays, with spots as rows and cell types as columns. Abundance also includes differences in exposure, so don't read it as a literal number of cells. Check the optimization diagnostics to see how the fit converged.

`ShapeMixConfig()` contains the original experiment settings. Use `use_shape=False` to try counts alone, or `device="cuda:0"` to use CUDA. You can change optimizer settings; `validate_protocol_v1()` checks them against the original defaults. The toy example uses a shorter run.

## About this code

The model code and tests came from the ShapeMix work in deconvATAC. This copy runs on its own, so you don't need deconvATAC installed. Data preparation and the full benchmark scripts aren't included here.

This is still research code. A new dataset may need different optimizer settings. There isn't a license file yet.
