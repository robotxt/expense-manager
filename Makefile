.PHONY: test_rcbc
test_rcbc:
	uv run main.py --path=./sources/rcbc.pdf --pwd=06151992

.PHONY: test_ub
test_ub:
	uv run main.py --path=./sources/ub.pdf --pwd=440944