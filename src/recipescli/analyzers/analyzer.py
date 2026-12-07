class RecipeAnalyzer:
    def __init__(self, data):
        self._data = data
        self._history = []

    def __call__(self, transformer):
        self._data = transformer(self._data)
        self._history.append(transformer.__name__)
        return self

    def __len__(self):
        return len(self._data)

    def __str__(self):
        if isinstance(self._data, str):
            if len(self._data) > 50:
                return self._data[:50] + "..."
            return self._data
        return str(self._data[:3])

    def history(self):
        return self._history
