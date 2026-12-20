import random

from mitmproxy import http


def request(flow: http.HTTPFlow) -> None:
    if flow.request.pretty_url == "https://api.ip.sb/ip":
        ip = f"192.0.2.{random.randint(1, 254)}"

        flow.response = http.Response.make(
            200,
            f"{ip}\n",
            {"Content-Type": "text/plain"},
        )
