import json, pathlib
h = pathlib.Path(__file__).parent
data = (h/'data'/'requests.json').read_text()
json.loads(data)
out = (h/'template.html').read_text().replace('/*DATA*/null', data.replace('</', '<\\/'))
(h/'index.html').write_text(out)
print('index.html', len(out))
