import json
import urllib.request

url = 'http://127.0.0.1:5000/match'
data = json.dumps({'vaga':'Desenvolvedor','requisitos':['Python','Flask']}).encode('utf-8')
req = urllib.request.Request(url, data=data, headers={'Content-Type':'application/json'})
try:
    with urllib.request.urlopen(req, timeout=10) as resp:
        print('STATUS', resp.status)
        print(resp.read().decode('utf-8'))
except Exception as e:
    import traceback
    print('ERROR')
    traceback.print_exc()
