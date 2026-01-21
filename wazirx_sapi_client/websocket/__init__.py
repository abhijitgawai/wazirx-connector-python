import sys

if sys.version_info < (3, 7):
    raise BaseException("Python>=3.7 required")

from wazirx_sapi_client.websocket.websocket_client import WebsocketClient
