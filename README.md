# Git Practice Playground

This repository contains a tiny Python project that is handy for practising Git workflows. The code models a simple inventory system and includes unit tests to experiment with branching, commits, and merges.

## Getting Started

1. Create and activate a virtual environment (optional but recommended).
2. Install test dependencies if you want to run the tests:
   ```bash
   pip install pytest
   ```
3. Run the demo script:
   ```bash
   python -m sample_app.main
   ```

The script prints a list of sample products. You can also provide your own data by passing a CSV file:

```bash
python -m sample_app.main --csv my_products.csv --category Stationery --export snapshot.json
```

A CSV row should look like this:

```
Notebook, Stationery, 5.1, 10
```

The unit tests live under `sample_app/tests`. You can run them with:

```bash
python -m pytest
```

Feel free to modify functions, adjust tests, or break things on purpose so you can try different Git commands.
