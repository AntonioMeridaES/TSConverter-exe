import os
import re
import sys
import urllib.request
from urllib.parse import urlparse
from PyQt5.QtCore import QThread, pyqtSignal


class UpdateCheckerThread(QThread):
    update_available = pyqtSignal(str, str)  # version, url

    def __init__(self, current_version, update_url):
        super().__init__()
        self.current_version = current_version
        self.update_url = update_url

    def run(self):
        try:
            req = urllib.request.Request(
                self.update_url,
                headers={'User-Agent': 'Mozilla/5.0'}
            )

            import ssl
            ctx = ssl.create_default_context()
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE

            with urllib.request.urlopen(req, timeout=5, context=ctx) as response:
                html = response.read().decode('utf-8', errors='ignore')

            os_tag = self._get_platform_tag()

            latest_version_str = self.current_version
            latest_exe_url = None

            for href, text in self._extract_links(html):
                if not href or href.strip() == '#':
                    continue

                version = self._extract_version_from_text(text, os_tag)
                if not version:
                    continue

                if self._is_greater(version, latest_version_str):
                    latest_version_str = version
                    latest_exe_url = self._build_absolute_url(href)

            if latest_exe_url and latest_version_str != self.current_version:
                self.update_available.emit(latest_version_str, latest_exe_url)

        except Exception as e:
            print(f"Error checking for updates: {e}")

    def _get_platform_tag(self):
        """
        Devuelve la etiqueta que debe buscarse en la web:

        - Windows normal: (Win)
        - Windows Legacy: (Old)
        - macOS: (Mac)

        La Legacy se detecta por el nombre del ejecutable generado:
        EKConverter_Legacy_Win7_vX.X.X.exe
        """
        if sys.platform == 'darwin':
            return 'Mac'

        if sys.platform == 'win32':
            exe_name = os.path.basename(sys.executable).lower()

            if 'legacy' in exe_name or 'win7' in exe_name or 'old' in exe_name:
                return 'Old'

            return 'Win'

        return 'Win'

    def _extract_links(self, html):
        """
        Extrae enlaces <a href="...">texto</a> sin depender del orden de atributos.
        Así funciona tanto si class aparece antes que href como al revés.
        """
        links = []

        anchor_pattern = re.compile(
            r'<a\b([^>]*)>(.*?)</a>',
            re.IGNORECASE | re.DOTALL
        )

        href_pattern = re.compile(
            r'href=[\'"]([^\'"]+)[\'"]',
            re.IGNORECASE
        )

        for match in anchor_pattern.finditer(html):
            attrs = match.group(1)
            text = self._strip_html(match.group(2))

            href_match = href_pattern.search(attrs)
            if not href_match:
                continue

            href = href_match.group(1)
            links.append((href, text))

        return links

    def _strip_html(self, text):
        text = re.sub(r'<[^>]+>', ' ', text)
        text = re.sub(r'\s+', ' ', text)
        return text.strip()

    def _extract_version_from_text(self, text, os_tag):
        """
        Busca textos como:
        EK Converter V 2.0.1 (Win)
        EK Converter V 2.0.1 (Mac)
        EK Converter V 2.0.1 (Old)
        """
        pattern = (
            r'EK\s*Converter\s*[vV]\s*'
            r'([\d\.]+)\s*'
            r'\(' + re.escape(os_tag) + r'\)'
        )

        match = re.search(pattern, text, re.IGNORECASE)
        if not match:
            return None

        return match.group(1)

    def _build_absolute_url(self, url):
        if url.startswith('http'):
            return url

        parsed_uri = urlparse(self.update_url)
        base_url = f'{parsed_uri.scheme}://{parsed_uri.netloc}'

        return base_url.rstrip('/') + '/' + url.lstrip('/')

    def _is_greater(self, v1, v2):
        def parse(v):
            return [int(x) for x in re.findall(r'\d+', v)]

        return parse(v1) > parse(v2)