import json
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app import app

with app.test_client() as client:
    rv = client.post('/match', json={'vaga':'Desenvolvedor','requisitos':['Python','Flask']})
    print('STATUS', rv.status_code)
    print(rv.get_data(as_text=True))
