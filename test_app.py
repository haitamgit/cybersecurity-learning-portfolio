import unittest
import app
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from html.parser import HTMLParser
from urllib.parse import urlsplit
class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]
        self.ids=set()
    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if tag in ('a','img'):
            self.links.append(attrs.get('href') or attrs.get('src'))

class SiteTests(unittest.TestCase):
    def test_home_and_project_pages(self):
        self.assertEqual(len(list(app.PUBLIC.glob('*.html'))),6)
        for file in app.PUBLIC.glob('*.html'):
            self.assertIn('Haitam',file.read_text(encoding='utf-8'))
    def test_local_navigation(self):
        for file in app.PUBLIC.glob('*.html'):
            parser=Links()
            parser.feed(file.read_text(encoding='utf-8'))
            for link in parser.links:
                target = urlsplit(link)
                if target.scheme or target.netloc:
                    continue
                destination = app.PUBLIC / target.path if target.path else file
                self.assertTrue(destination.is_file(), link)
                if target.fragment:
                    linked_page = Links()
                    linked_page.feed(destination.read_text(encoding='utf-8'))
                    self.assertIn(target.fragment, linked_page.ids, link)

    def test_case_studies_have_three_captioned_steps(self):
        for file in app.PUBLIC.glob('*.html'):
            if file.name == 'index.html':
                continue
            document = file.read_text(encoding='utf-8')
            self.assertEqual(document.count('<section class="step">'), 3, file.name)
            self.assertEqual(document.count('<figcaption>'), 3, file.name)
