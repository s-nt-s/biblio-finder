"""Production WSGI server for book searches."""

import logging

from core.finder import Finder
from core.model import BookQuery
from tiny_server.server import Server, ServerException
from http import HTTPStatus
from os import environ

import sys


LOGGER = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


def get_tuple(name: str) -> tuple[str, ...]:
    return tuple(
        i for i in
        map(str.strip, environ.get(name, "").split())
        if i
    )


S = Server(sys.argv[1])
F = Finder(
    ebiblio=get_tuple("EBIBLIO_URL"),
    opac=get_tuple("OPAC_URL")
)


@S.route("/search")
def search(
    title: str = None,
    author: str = None,
    lang: str = None,
    format: str = None
):
    if title is None and author is None:
        raise ServerException(
            HTTPStatus.FORBIDDEN,
            "Parámetros incorrectos"
        )
    q = BookQuery(
        title=title,
        author=author,
        lang=lang or "spa",
        format=format
    )
    books = F.search(q)
    return books


S.start()
