"""Restrict lab exercises to a direct, unproxied local connection."""
import re
import urllib.request


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def open_local(request, timeout):
    if not re.fullmatch(r"http://127\.0\.0\.1:[1-9][0-9]{0,4}/(?:admin/fault|reservations)", request.full_url):
        raise ValueError("unapproved lab endpoint")
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
    return opener.open(request, timeout=timeout)
