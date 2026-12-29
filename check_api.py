import json
from http.client import HTTPConnection

for _ in range(2):
    for number, code, payload in [(101, 200, dict(id=101, due_cents=1500, currency='USD')),
                                  (999, 404, dict(error='order_not_found'))]:
        conn = HTTPConnection('127.0.0.1', 8765, timeout=3)
        conn.request('GET', '/orders/' + str(number))
        response = conn.getresponse()
        assert response.status == code
        assert response.getheader('Content-Type') == 'application/json'
        assert json.load(response) == payload
        print('PASS', number, code)
        conn.close()
