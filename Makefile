.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1942 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1942 demo
grafico:
	./bin/ara1942 grafico assets/grafico.svg
serve:
	./bin/ara1942 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1942 grafico /tmp/ara1942-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1942-grafico-check.svg
	./bin/ara1942 demo > /dev/null
	./bin/ara1942 harvest exemplo/harvest.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
