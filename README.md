# Hierarchical File Organization via Graph Community Detection

**Formal implementation of graph-based hierarchical file organization using the Leiden algorithm for community detection.**

This repository implements the complete pipeline from formal specification, including optimal threshold selection, hierarchical community detection, and intrinsic evaluation metrics.

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Fix common docx package issue (if needed)
python fix_docx.py

# Open and run the notebook
jupyter notebook hierarchical_file_organization_fixed.ipynb
```

## Usage

### Quick Test (Recommended First Run)

```python
# In the notebook
config = HyperParameters(
    test_mode=True,      # Use small subset
    n_test_files=30,     # 30 files for quick testing
    n_grid=10            # Coarse grid search
)
# Run all cells → Results in ~2-5 minutes
```

### Full Dataset

```python
config = HyperParameters(
    test_mode=False,     # Use full dataset
    n_grid=20            # Fine grid search
)
# Run all cells → Results in ~30-60 minutes
```

## Outputs

All results saved to `hierarchical_org_output/`:

- `hyperparameters.json` - Your configuration
- `results/intrinsic_metrics.json` - Silhouette, Coverage, Modularity
- `results/threshold_selection.json` - Algorithm 1 results
- `results/community_assignments.json` - File-to-community mappings
- `graphs/similarity_graph.graphml` - Visualization-ready graph

## Algorithms

### Algorithm 1: Optimal Threshold Selection
Multi-objective optimization to find the best similarity threshold:
```
L(τ) = α·L_depth(τ) + β·L_mod(τ) + γ·L_size(τ)
```

### Algorithm 2: Hierarchical Leiden
Graph-based community detection with:
- Resolution parameters: γ₁ < γ₂ < ... < γₗ
- Refinement property verification
- Deterministic results with fixed seed

### Algorithm 3: Complete Pipeline
End-to-end system combining:
1. Embedding extraction (SentenceTransformers)
2. Threshold selection (Algorithm 1)
3. Graph construction (cosine similarity)
4. Hierarchical detection (Algorithm 2)
5. Intrinsic evaluation

## Evaluation Metrics

**Silhouette Score** - Cluster cohesion (target: > 0.3)  
**Coverage** - Edges within communities (target: > 0.7)  
**Modularity** - Partition quality (target: > 0.3)  

See [README_FORMAL.md](README_FORMAL.md) for detailed interpretation.

## Hyperparameter Tuning

Load example configurations:
```python
with open('hyperparameter_examples.json', 'r') as f:
    configs = json.load(f)

# Try different settings
config = HyperParameters(**configs['configurations']['experiment_fine_granularity'])
```

10 pre-configured examples provided:
- `test_quick` - Fast debugging (20 files, 2 min)
- `test_standard` - Standard test (30 files, 5 min)
- `experiment_fine_granularity` - More, smaller communities
- `experiment_coarse_granularity` - Fewer, larger communities
- `full_default` - Production settings
- ...and 5 more variants

## Documentation

- **[README_FORMAL.md](README_FORMAL.md)** - Complete documentation with complexity analysis, metric interpretation, and troubleshooting
- **[INSTALLATION_FIX.md](INSTALLATION_FIX.md)** - Fix for common docx package error
- **[hyperparameter_examples.json](hyperparameter_examples.json)** - 10 example configurations with usage guide

## Installation Troubleshooting

### Common Issue: ModuleNotFoundError for 'exceptions'

**Quick Fix:**
```bash
pip uninstall docx
pip install python-docx
# Then restart your Jupyter kernel
```

Or run the fix script:
```bash
python fix_docx.py
```

See [INSTALLATION_FIX.md](INSTALLATION_FIX.md) for details.

## Repository Structure

```
.
├── hierarchical_file_organization_fixed.ipynb  # Main notebook
├── requirements.txt                             # Dependencies
├── hyperparameter_examples.json                 # Example configs
├── fix_docx.py                                  # Utility script
├── README.md                                    # This file
├── README_FORMAL.md                             # Detailed docs
├── INSTALLATION_FIX.md                          # Troubleshooting
└── .gitignore                                   # Git ignore rules
```

## Citation

If you use this implementation, please cite:

```bibtex
@article{hierarchical_file_org,
  title={Hierarchical File Organization via Graph Community Detection},
  year={2024}
}

@article{leiden,
  title={From Louvain to Leiden: guaranteeing well-connected communities},
  author={Traag, Vincent A and Waltman, Ludo and Van Eck, Nees Jan},
  journal={Scientific reports},
  year={2019}
}
```

## Key Parameters

**To get more communities:**
- Increase `resolution_params` (e.g., [1.0, 4.0])
- Decrease `min_community_size`

**To get fewer communities:**
- Decrease `resolution_params` (e.g., [0.3, 1.0])
- Increase `min_community_size`

**To improve metrics:**
- Low Silhouette → Increase `tau_min`
- Low Coverage → Decrease `resolution_params`
- Low Modularity → Increase `beta` weight

See README_FORMAL.md for complete tuning guide.

## License

[Add your license here - e.g., MIT, Apache 2.0, etc.]

## Contributing

Contributions welcome! Please open an issue or submit a pull request.

## Contact

[Add your contact information]

---

**Built with:** Python, igraph, leidenalg, sentence-transformers, scikit-learn
