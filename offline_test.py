"""Exercise the HTTP handler in memory, without a listening socket."""
from io import BytesIO
from unittest.mock import Mock
import json
from server import Handler

for _ in range(2):
    for path, code, payload in [('101', 200, dict(id=101, due_cents=1500, currency='USD')),
                                ('999', 404, dict(error='order_not_found'))]:
        request = Mock()
        request.makefile.return_value = BytesIO(f'GET /orders/{path} HTTP/1.0\r\n\r\n'.encode())
        outgoing = BytesIO()
        request.sendall.side_effect = outgoing.write
        Handler(request, ('127.0.0.1', 12345), Mock())
        headers, body = outgoing.getvalue().split(b'\r\n\r\n', 1)
        assert headers.split()[1] == str(code).encode()
        assert b'Content-Type: application/json' in headers
        assert json.loads(body) == payload
        print('PASS', path, code)
