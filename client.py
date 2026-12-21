import urllib.request
import urllib.parse

BASE = 'http://127.0.0.1:8765'

def get(path, params=None):
    url = BASE + path
    if params:
        url += '?' + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url) as resp:
        print(resp.status, resp.read().decode())

print('/health:')
get('/health')
print('\n/predict?text=Ошибка игры:')
get('/predict', {'text': 'Ошибка игры'})
print('\n/predict?text=Оплата билета:')
get('/predict', {'text': 'Оплата билета'})
print('\n/predict без текста:')
get('/predict')
print('\n/unknown:')
get('/unknown')