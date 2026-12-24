import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Classify a vector with deterministic k-nearest-neighbor voting and stable tie breaking.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
