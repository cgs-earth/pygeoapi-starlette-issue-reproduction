This is a repo used to demonstrate https://github.com/geopython/pygeoapi/pull/2094 

To reproduce run the server with `make deps && make dev`. Then in a separate terminal run  `curl http://localhost:5005/collections/test/items`. You will then see the error `h11._util.LocalProtocolError: Too much data for declared Content-Length` in the server logs. The makefile uses uv so the versions are locked for reproducibility. 

It will generate an error somewhat like this

```
INFO:     127.0.0.1:62346 - "GET /collections/test/items HTTP/1.1" 204 No Content
ERROR:    Exception in ASGI application
Traceback (most recent call last):
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/uvicorn/protocols/http/h11_impl.py", line 403, in run_asgi
    result = await app(  # type: ignore[func-returns-value]
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/uvicorn/middleware/proxy_headers.py", line 60, in __call__
    return await self.app(scope, receive, send)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/applications.py", line 113, in __call__
    await self.middleware_stack(scope, receive, send)
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/middleware/errors.py", line 186, in __call__
    raise exc
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/middleware/errors.py", line 164, in __call__
    await self.app(scope, receive, _send)
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/middleware/cors.py", line 85, in __call__
    await self.app(scope, receive, send)
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/middleware/exceptions.py", line 63, in __call__
    await wrap_app_handling_exceptions(self.app, conn)(scope, receive, send)
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/_exception_handler.py", line 53, in wrapped_app
    raise exc
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/_exception_handler.py", line 42, in wrapped_app
    await app(scope, receive, sender)
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/routing.py", line 716, in __call__
    await self.middleware_stack(scope, receive, send)
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/routing.py", line 736, in app
    await route.handle(scope, receive, send)
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/routing.py", line 462, in handle
    await self.app(scope, receive, send)
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/routing.py", line 716, in __call__
    await self.middleware_stack(scope, receive, send)
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/routing.py", line 736, in app
    await route.handle(scope, receive, send)
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/routing.py", line 290, in handle
    await self.app(scope, receive, send)
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/routing.py", line 78, in app
    await wrap_app_handling_exceptions(app, request)(scope, receive, send)
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/_exception_handler.py", line 53, in wrapped_app
    raise exc
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/_exception_handler.py", line 42, in wrapped_app
    await app(scope, receive, sender)
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/routing.py", line 76, in app
    await response(scope, receive, send)
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/responses.py", line 165, in __call__
    await send({"type": prefix + "http.response.body", "body": self.body})
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/_exception_handler.py", line 39, in sender
    await send(message)
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/_exception_handler.py", line 39, in sender
    await send(message)
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/starlette/middleware/errors.py", line 161, in _send
    await send(message)
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/uvicorn/protocols/http/h11_impl.py", line 500, in send
    output = self.conn.send(event=h11.Data(data=data))
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/h11/_connection.py", line 538, in send
    data_list = self.send_with_data_passthrough(event)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/h11/_connection.py", line 571, in send_with_data_passthrough
    writer(event, data_list.append)
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/h11/_writers.py", line 65, in __call__
    self.send_data(event.data, write)
  File "/Users/cloftus/github/reproducePygeoapi/.venv/lib/python3.12/site-packages/h11/_writers.py", line 91, in send_data
    raise LocalProtocolError("Too much data for declared Content-Length")
h11._util.LocalProtocolError: Too much data for declared Content-Length
```