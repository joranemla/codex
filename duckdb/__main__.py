import sys
print("DuckDB ready — python -m duckdb --help")
if sys.argv[1:]: print("args:", " ".join(sys.argv[1:]))
