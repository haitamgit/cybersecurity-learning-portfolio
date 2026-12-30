import unittest
import app
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from html.parser import HTMLParser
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
                if link.startswith('#'):
                    self.assertIn(link[1:],parser.ids)
                elif ':' not in link:
                    self.assertTrue((app.PUBLIC/link).is_file(),link)
