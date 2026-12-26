"""Generate the public HTML pages using Python 3.11+ and the committed data."""

from article import article
from bench import compare
from distribution import feed, portable, site_map
from home import home
from layout import STUDIES, Page, write


def main():
    for lang in [0, 1]:
        page = Page(lang, "")
        write(page.folder + "index.html", home(page))
        page = Page(lang, "compare/")
        body = compare(page)
        write(page.folder + "index.html", body)
        write(page.folder + "plum-bench.html", portable(page, body))
        write(Page(lang, "").folder + "feed.xml", feed(lang))
        for number, item in STUDIES.items():
            page = Page(lang, f"notes/{item['slug']}/")
            write(page.folder + "index.html", article(page, number))
    site_map()


if __name__ == "__main__":
    main()
