.PHONY: run test smoke
run:
	python3 main.py
test:
	python3 -m unittest discover -s tests -v
smoke:
	python3 main.py instances/N10.json --replicas 1 --limite 100 --iteraciones 2 --salida prueba
