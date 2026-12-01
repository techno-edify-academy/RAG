from importlib import import_module

try:
	downloader = import_module("gensim.downloader")
except ModuleNotFoundError as exc:
	if exc.name == "gensim":
		raise ModuleNotFoundError(
			"gensim is not installed. Install it with: python -m pip install gensim"
		) from exc
	raise

model = downloader.load('glove-wiki-gigaword-100')  # Load the GloVe model

model["tower"]