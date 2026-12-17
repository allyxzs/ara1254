# ARA 1254 Pricing Simulator — Python, standard library only.
.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1254 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1254 demo
grafico:
	./bin/ara1254 grafico assets/grafico.svg
serve:
	./bin/ara1254 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1254 grafico /tmp/ara1254-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1254-grafico-check.svg
	./bin/ara1254 demo > /dev/null
	./bin/ara1254 simulate exemplo/dados.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
