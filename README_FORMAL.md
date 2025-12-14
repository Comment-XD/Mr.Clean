# Hierarchical File Organization via Graph Community Detection
## Formal Implementation of Algorithms 1, 2, and 3

This notebook implements the complete pipeline from the formal specification document with Leiden-based hierarchical community detection, intrinsic evaluation metrics, and hyperparameter configuration for iterative testing.

---

## Overview

This implementation follows the exact algorithms specified in the PDF:

1. **Algorithm 1: Optimal Threshold Selection** - Multi-objective optimization to find the best similarity threshold
2. **Algorithm 2: Hierarchical Leiden Community Detection** - Hierarchical graph partitioning with refinement guarantees
3. **Algorithm 3: Complete Pipeline** - End-to-end file organization system

### Key Differences from Previous Implementation

**IMPORTANT**: This notebook uses:
- **Leiden algorithm** for community detection (not BERTopic)
- **Formal graph-based approach** from the PDF specification
- **Intrinsic metrics** (Silhouette, Coverage, Modularity) as evaluation
- **Hyperparameter JSON configuration** for iterative testing
- **Test mode** for preliminary exploration on small subsets

---

## Notebook Structure

### Section 1-2: Setup and Configuration
- **Cell 1**: Import dependencies (igraph, leidenalg, sentence-transformers)
- **Cell 2-3**: Hyperparameter configuration with JSON serialization

### Section 3: Dataset Creation
- **Cell 4-5**: Create MMLU dataset with ground truth labels
- Supports **test mode** for quick preliminary testing

### Section 4: STEP 1 - Embedding Extraction
- **Cell 6**: Extract text content from all files
- **Cell 7**: Generate semantic embeddings using SentenceTransformers

### Section 5: STEP 2 - Threshold Computation (Algorithm 1)
- **Cell 8**: Graph construction function (`build_similarity_graph`)
- **Cell 9**: Hierarchical Leiden implementation
- **Cell 10**: Objective function components (depth, modularity, size penalties)
- **Cell 11**: Complete Algorithm 1 implementation
- **Cell 12**: Execute threshold selection

**Implements Definition 3.1 (Composite Objective Function):**
```
L(τ) = α·L_depth(τ) + β·L_mod(τ) + γ·L_size(τ)
```

### Section 6: STEP 3 - Architectural Computation (Algorithm 2)
- **Cell 13**: Build final similarity graph with optimal threshold τ*
- **Cell 14**: Execute hierarchical Leiden community detection

**Implements Algorithm 2 with:**
- Resolution parameters: γ₁ < γ₂ < ... < γₗ
- Induced subgraph extraction
- Refinement property verification

### Section 7: STEP 4 - Final Evaluation (Intrinsic Metrics)
- **Cell 15**: Intrinsic metric computation functions
- **Cell 16**: Compute and display all metrics
- **Cell 17**: Save metrics to JSON

**Computes Section 6.1 Intrinsic Metrics:**
- **Silhouette Coefficient** (Definition 6.1): Measures cluster cohesion
- **Coverage** (Definition 6.2): Fraction of edges within communities
- **Modularity** (Definition 2.7): Quality of graph partition

### Section 8-9: Output and Summary
- **Cell 18**: Generate community assignments for all files
- **Cell 19**: Complete results summary

### Section 10: Iteration Guide
- Instructions for testing different hyperparameter configurations

---

## Hyperparameter Configuration

All hyperparameters are stored in a `HyperParameters` dataclass and saved to JSON for reproducibility and iteration.

### Key Parameters

#### Dataset Parameters
```python
test_mode: bool = True           # Enable for quick testing
n_test_files: int = 30          # Number of files in test mode
mmlu_samples_per_subject: int = 10  # Samples per subject
```

#### Embedding Parameters
```python
embedding_model: str = 'all-mpnet-base-v2'  # SentenceTransformer model
embedding_batch_size: int = 32
```

#### Algorithm 1: Threshold Selection
```python
tau_min: float = 0.3            # Minimum threshold
tau_max: float = 0.9            # Maximum threshold
n_grid: int = 20                # Grid search resolution
alpha: float = 0.5              # Depth weight (Equation 11)
beta: float = 0.3               # Modularity weight (Equation 11)
gamma_weight: float = 0.2       # Size weight (Equation 11)
d_target: int = 3               # Target hierarchy depth
s_min: int = 5                  # Minimum community size
s_max: int = 20                 # Maximum community size
q_min: float = 0.3              # Minimum modularity
```

#### Algorithm 2: Hierarchical Leiden
```python
n_levels: int = 2               # Number of hierarchy levels L
resolution_params: [0.5, 2.0]   # [γ₁, γ₂] with γ₁ < γ₂
min_community_size: int = 3     # Minimum size for subdivision
random_seed: int = 42           # For reproducibility
n_iterations: int = 10          # Leiden algorithm iterations
```

---

## Usage

### Quick Start (Test Mode)

For preliminary exploration with a small subset:

```python
# Cell 3: Set test_mode=True
config = HyperParameters(
    test_mode=True,       # Quick testing
    n_test_files=30,      # Small subset
    n_grid=10             # Coarse grid
)
```

Then run all cells. Results will use only 30 files for fast iteration.

### Full Dataset Mode

For complete analysis:

```python
# Cell 3: Set test_mode=False
config = HyperParameters(
    test_mode=False,      # Full dataset
    n_grid=20             # Fine grid
)
```

### Iterative Testing

To test different hyperparameter configurations:

#### Method 1: Modify and Re-run
```python
# Cell 3
config = HyperParameters(
    test_mode=True,
    tau_min=0.4,                    # NEW: Narrower range
    tau_max=0.8,                    # NEW
    resolution_params=[1.0, 3.0],   # NEW: Different granularity
    alpha=0.6,                      # NEW: Higher depth weight
    beta=0.25,                      # NEW
    gamma_weight=0.15               # NEW
)
```

Then **run cells 4-19** to execute the full pipeline with new parameters.

#### Method 2: Load and Modify
```python
# Load previous configuration
config = HyperParameters.load(Path("./hierarchical_org_output/hyperparameters.json"))

# Modify specific parameters
config.resolution_params = [0.8, 2.5]
config.alpha = 0.6

# Save new configuration
config.save(Path("./hierarchical_org_output/hyperparameters_v2.json"))
```

---

## Output Files

All outputs are saved to `hierarchical_org_output/`:

### Configuration and Metadata
- `hyperparameters.json` - Complete hyperparameter configuration

### Algorithm Results
- `results/threshold_selection.json` - Algorithm 1 results with all tested thresholds
- `results/intrinsic_metrics.json` - Complete intrinsic evaluation metrics
- `results/community_assignments.json` - File-to-community mappings
- `results/complete_summary.json` - Comprehensive pipeline summary

### Graph Data
- `graphs/similarity_graph.graphml` - Final similarity graph (can be visualized in Gephi, Cytoscape)
- `embeddings.npy` - Document embeddings (NumPy format)

### Dataset
- `dataset/` - Generated MMLU files
- `dataset/ground_truth.json` - Ground truth category labels

---

## Intrinsic Metrics Interpretation

### Silhouette Score (Definition 6.1)
```
Range: [-1, 1]
Target: > 0.3
```
- **> 0.5**: Well-separated clusters
- **0.3-0.5**: Reasonable separation
- **0.1-0.3**: Weak separation
- **< 0.1**: Poor clustering

**Interpretation**: Measures how similar files are to their own community compared to other communities.

### Coverage (Definition 6.2)
```
Range: [0, 1]
Target: > 0.7
```
- **> 0.8**: Excellent community structure
- **0.6-0.8**: Good community structure
- **0.4-0.6**: Moderate structure
- **< 0.4**: Weak communities

**Interpretation**: Fraction of edges that fall within communities (higher = better).

### Modularity (Definition 2.7)
```
Range: [-0.5, 1]
Target: > 0.3
```
- **> 0.5**: Strong community structure
- **0.3-0.5**: Significant community structure
- **0.2-0.3**: Moderate structure
- **< 0.2**: Weak structure

**Interpretation**: Measures the quality of the partition compared to a random graph.

---

## Algorithm Complexity

### Algorithm 1: Optimal Threshold Selection
**Time Complexity**: O(N_grid · (n² + m + n log n))
- Graph construction: O(n²)
- Leiden algorithm: O(m + n log n) per threshold
- Objective computation: O(k + n)

**Space Complexity**: O(n² + m)

### Algorithm 2: Hierarchical Leiden
**Time Complexity**: O(L · (m + n log n))
- L levels of community detection
- Each level processes induced subgraphs

**Space Complexity**: O(n + m)

### Total Pipeline
**Time Complexity**: O(n·d + N_grid·n² + L·(n² + n log n))
- d: embedding dimension
- N_grid: threshold grid size
- L: hierarchy levels

---

## Mathematical Guarantees

### Theorem 4.7: Refinement Property
Algorithm 2 produces a hierarchical partition satisfying:
```
∀C^(ℓ+1)_i ∈ P^(ℓ+1), ∃! C^(ℓ)_j ∈ P^(ℓ) : C^(ℓ+1)_i ⊆ C^(ℓ)_j
```

**Verification**: The notebook explicitly checks this property in Algorithm 2 (line 19-21).

### Theorem 4.8: Determinism
Given fixed seed σ, Algorithm 2 produces identical output for identical input.

**Implementation**: Set `random_seed=42` in configuration for reproducibility.

---

## Comparison with PDF Specification

| Component | PDF Specification | This Implementation |
|-----------|------------------|-------------------|
| Embedding Model | Any ϕ : F → ℝᵈ | SentenceTransformers |
| Similarity Function | Cosine (Def 2.2) | sklearn cosine_similarity |
| Graph Construction | Definition 2.1 | `build_similarity_graph()` |
| Community Detection | Leiden (Section 4.1) | leidenalg library |
| Threshold Selection | Algorithm 1 | Cell 11 |
| Hierarchy Building | Algorithm 2 | Cell 14 |
| Objective Function | Definition 3.1 | Cell 10 |
| Intrinsic Metrics | Section 6.1 | Cell 15-16 |
| Resolution Scaling | Theorem 4.4 | `resolution_params` |

---

## Dependencies

### Required Packages
```bash
pip install numpy
pip install sentence-transformers
pip install scikit-learn
pip install networkx
pip install python-igraph
pip install leidenalg
pip install datasets  # HuggingFace
pip install tika
pip install python-docx
```

### Optional (for visualization)
```bash
pip install plotly  # For interactive visualizations
pip install matplotlib  # For basic plots
```

---

## Testing Strategy

### Phase 1: Small Test (30 files)
```python
config = HyperParameters(test_mode=True, n_test_files=30, n_grid=10)
```
- **Purpose**: Verify implementation, debug issues
- **Runtime**: ~2-5 minutes
- **Use for**: Initial development, quick iterations

### Phase 2: Medium Test (100 files)
```python
config = HyperParameters(test_mode=False, mmlu_samples_per_subject=5, n_grid=15)
```
- **Purpose**: Test hyperparameter sensitivity
- **Runtime**: ~10-20 minutes
- **Use for**: Hyperparameter tuning

### Phase 3: Full Dataset
```python
config = HyperParameters(test_mode=False, mmlu_samples_per_subject=10, n_grid=20)
```
- **Purpose**: Final evaluation, publication results
- **Runtime**: ~30-60 minutes
- **Use for**: Final experiments

---

## Troubleshooting

### Issue: Graph Disconnected
**Symptom**: "Graph disconnected, skipping" messages in threshold selection

**Solutions**:
1. Lower `tau_min` (e.g., from 0.3 to 0.2)
2. Increase `tau_max` (e.g., from 0.9 to 0.95)
3. Check that embeddings are properly normalized

### Issue: No Valid Threshold Found
**Symptom**: "No valid threshold found" error

**Solutions**:
1. Expand threshold range: `tau_min=0.2, tau_max=0.95`
2. Increase grid size: `n_grid=30`
3. Relax constraints: lower `q_min`, widen `[s_min, s_max]`

### Issue: Poor Intrinsic Metrics
**Symptom**: Low silhouette, coverage, or modularity scores

**Solutions**:
1. Adjust resolution parameters: try `[0.3, 1.5]` for smaller communities
2. Modify objective weights: increase `beta` to prioritize modularity
3. Change embedding model: try 'all-mpnet-base-v2' (better) or 'all-MiniLM-L6-v2' (faster)

### Issue: Too Many/Few Communities
**Symptom**: Hierarchy too granular or too coarse

**Solutions**:
- **Too many**: Decrease resolution params (e.g., `[0.3, 1.0]`)
- **Too few**: Increase resolution params (e.g., `[1.0, 4.0]`)
- Adjust `min_community_size` to control subdivision

---

## Extending the Implementation

### Add ArXiv Papers
Uncomment and adapt the ArXiv dataset creator from the original implementation (similar to MMLUDatasetCreator).

### Add Extrinsic Evaluation
If ground truth labels are available, add:
```python
from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score

# Definitions 6.3 and 6.4
ari = adjusted_rand_score(true_labels, predicted_labels)
nmi = normalized_mutual_info_score(true_labels, predicted_labels)
```

### Generate Folder Labels
Implement label generation using TF-IDF or LLM-based naming:
```python
def generate_labels(community_files, method='tfidf'):
    # Extract keywords from files in community
    # Return descriptive label
    pass
```

### Visualize Hierarchy
Use the similarity graph for visualization:
```python
import networkx as nx
G = nx.read_graphml(str(GRAPHS_DIR / "similarity_graph.graphml"))
# Visualize with networkx, plotly, or export to Gephi
```

---

## Citation

If using this implementation, please cite the formal specification document and relevant papers:

```bibtex
@article{hierarchical_file_org,
  title={Hierarchical File Organization via Graph Community Detection},
  author={[Your Name]},
  year={2024}
}

@article{leiden,
  title={From Louvain to Leiden: guaranteeing well-connected communities},
  author={Traag, Vincent A and Waltman, Ludo and Van Eck, Nees Jan},
  journal={Scientific reports},
  year={2019}
}
```

---

## License

This implementation follows the algorithms from the formal specification document. Please ensure compliance with relevant licenses for dependencies (igraph, leidenalg, sentence-transformers, etc.).

---

## Contact and Support

For questions about:
- **Algorithm specification**: Refer to the formal PDF document
- **Implementation details**: Check inline code comments
- **Hyperparameter tuning**: See Section 10 of the notebook
- **Bugs or issues**: Review troubleshooting section above

---

## Summary

This notebook provides a complete, formally-grounded implementation of hierarchical file organization using graph community detection with:

Exact algorithms from the PDF specification  
Leiden-based community detection (not BERTopic)  
Intrinsic evaluation metrics (Silhouette, Coverage, Modularity)  
JSON-based hyperparameter configuration for iteration  
Test mode for preliminary exploration  
Complete mathematical guarantees (refinement property, determinism)  
Comprehensive output files for analysis  

**Ready for research, experimentation, and iterative hyperparameter tuning.**
