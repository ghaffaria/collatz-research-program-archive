.PHONY: verify test

verify:
	python3 code/verify_manifest.py . PUBLIC_MANIFEST.json

test:
	python3 -m unittest discover -s tests -v
