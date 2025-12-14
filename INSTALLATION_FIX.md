# Installation Guide - Fix for docx Module Error

## The Problem

You're encountering this error:
```
ModuleNotFoundError: No module named 'exceptions'
```

This happens because there are **two different packages** with similar names:
1. `docx` - Old, deprecated, broken package (WRONG)
2. `python-docx` - Correct, maintained package (CORRECT)

## Quick Fix

### Option 1: Run the Fix Script (Easiest)

```bash
python fix_docx.py
```

Then restart your Jupyter kernel: `Kernel -> Restart Kernel`

### Option 2: Manual Fix

```bash
# 1. Uninstall the wrong package
pip uninstall docx

# 2. Install the correct package  
pip install python-docx

# 3. Restart your Python kernel/environment
```

### Option 3: Use the Fixed Notebook

The notebook `hierarchical_file_organization_fixed.ipynb` has built-in handling for this issue:
- Cell 0 will automatically fix the package
- Gracefully falls back to .txt/.md files if docx isn't available
- No crashes if docx is missing

## Complete Installation (Fresh Start)

If you want to install all dependencies from scratch:

```bash
# Core dependencies
pip install numpy
pip install sentence-transformers
pip install scikit-learn
pip install networkx
pip install python-igraph
pip install leidenalg
pip install datasets
pip install python-docx  # Note: python-docx, not docx!

# Optional (for full functionality)
pip install tika           # For parsing docx files
pip install plotly         # For visualizations
```

## Verify Installation

Test that python-docx is working:

```python
from docx import Document
print("SUCCESS!")
```

If you see "SUCCESS!" - you're good to go!

## What if I Can't Install python-docx?

No problem! The fixed notebook will:
1. Skip docx file creation and only create .txt/.md files
2. Skip docx file parsing and only read .txt/.md files
3. Continue working perfectly with text-based files

You'll see this message:
```
Warning: python-docx not available
DOCX file creation will be skipped. Only .txt and .md files will be created.
```

This is perfectly fine for testing and will not affect the algorithms.

## Why This Happens

The old `docx` package was abandoned years ago and imports from `exceptions` which was removed in Python 3. The correct package `python-docx` is actively maintained and works with modern Python.

Always use: **`pip install python-docx`**
Never use: ~~`pip install docx`~~

## Troubleshooting

### Issue: Still getting the error after fixing

**Solution**: Restart your Jupyter kernel
- In Jupyter: `Kernel -> Restart Kernel`
- In VS Code: Restart the Python interpreter
- In command line: Exit and restart Python

### Issue: pip command not found

**Solution**: Use pip with Python module syntax
```bash
python -m pip uninstall docx
python -m pip install python-docx
```

### Issue: Permission denied

**Solution**: Add `--user` flag
```bash
pip install --user python-docx
```

### Issue: Multiple Python versions

**Solution**: Use the specific Python version
```bash
python3 -m pip install python-docx
# or
python3.11 -m pip install python-docx
```

## Next Steps

After fixing the docx issue:

1. Use the **fixed notebook**: `hierarchical_file_organization_fixed.ipynb`
2. The fixed notebook has:
   - Cell 0 that auto-fixes the package
   - Graceful fallbacks if docx unavailable
   - Better error handling
3. Run all cells normally

## Files to Use

- `hierarchical_file_organization_fixed.ipynb` - Use this one (has fixes)
- `fix_docx.py` - Standalone script to fix the issue
- This file - Installation guide

## Summary

```bash
# The one command you need:
pip install python-docx

# Then restart your kernel and run the fixed notebook
```

That's it! You're ready to go.
