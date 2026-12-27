# knn-classifier

Classify a numeric feature vector with Euclidean k-nearest-neighbor voting and deterministic tie breaking.

## Python API

```python
from knn_classifier import solve
label = solve(train_rows, labels, query, k)
```

`train_rows` is a list of equal-length numeric vectors; `labels` contains one label per row; `query` has the same feature count; and `k` selects the nearest neighbors. The predicted label is returned. Equal vote counts are resolved by the label’s string form.

```python
from knn_classifier import solve
print(solve([[0, 0], [1, 1], [5, 5]], ["near", "near", "far"], [0.2, 0.2], 3))  # near
```

The implementation does not scale features or choose `k`; prepare the data and select those settings for your use case.

## Tests

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```
