import re
import urllib.request
from PyQt5.QtCore import QThread, pyqtSignal

class UpdateCheckerThread(QThread):
    update_available = pyqtSignal(str, str) # version, url

    def __init__(self, current_version, update_url):
        super().__init__()
        self.current_version = current_version
        self.update_url = update_url

    def run(self):
        try:
            req = urllib.request.Request(self.update_url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=5) as response:
                html = response.read().decode('utf-8')
                
            import sys
            # Determinar la plataforma actual
            if sys.platform == 'win32':
                os_tag = r'\(Win\)'
            elif sys.platform == 'darwin':
                os_tag = r'\(Mac\)'
            else:
                os_tag = r'\(Win\)' # Fallback
                
            # Buscar botones con la clase 'software' que tengan 'EK Converter V X.X (OS_TAG)'
            pattern = r'<a[^>]+class=[\'"][^\'"]*software[^\'"]*[\'"][^>]+href=[\'"]([^\'"]+)[\'"][^>]*>.*?EK\s*Converter\s*[vV]\s*([\d\.]+)\s*' + os_tag + r'.*?</a>'
            
            matches = re.findall(pattern, html, re.IGNORECASE | re.DOTALL)
            
            latest_version_str = self.current_version
            latest_exe_url = None
            
            for url, v_str in matches:
                # Omitir enlaces vacÃ­os o temporales
                if not url or url.strip() == '#' or url.strip() == '':
                    continue
                    
                if self._is_greater(v_str, latest_version_str):
                    latest_version_str = v_str
                    # Si el link es relativo, construir la URL completa
                    if url.startswith('http'):
                        latest_exe_url = url
                    else:
                        # Extraer dominio base si la URL de actualizaciÃ³n es completa
                        from urllib.parse import urlparse
                        parsed_uri = urlparse(self.update_url)
                        base_url = '{uri.scheme}://{uri.netloc}'.format(uri=parsed_uri)
                        latest_exe_url = base_url.rstrip('/') + '/' + url.lstrip('/')
            
            if latest_exe_url and latest_version_str != self.current_version:
                self.update_available.emit(latest_version_str, latest_exe_url)
                
        except Exception as e:
            print(f"Error checking for updates: {e}")

    def _is_greater(self, v1, v2):
        def parse(v):
            return [int(x) for x in re.findall(r'\d+', v)]
        return parse(v1) > parse(v2)

