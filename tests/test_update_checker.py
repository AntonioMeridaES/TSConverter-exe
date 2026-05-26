import pytest
from unittest.mock import patch, MagicMock
import sys
from app_core.update_checker import UpdateCheckerThread

@pytest.fixture
def checker():
    return UpdateCheckerThread("1.0.0", "http://example.com/update")

def test_is_greater(checker):
    assert checker._is_greater("1.0.1", "1.0.0") is True
    assert checker._is_greater("2.0.0", "1.9.9") is True
    assert checker._is_greater("1.10.0", "1.2.0") is True
    assert checker._is_greater("1.0.0", "1.0.1") is False
    assert checker._is_greater("1.0.0", "1.0.0") is False
    assert checker._is_greater("v1.1", "1.0") is True

@patch('app_core.update_checker.urllib.request.urlopen')
def test_run_update_available(mock_urlopen, checker, qtbot):
    # Mock HTML response
    mock_response = MagicMock()
    mock_response.read.return_value = b'<a class="software" href="/download/ek_converter_v2.0.0.exe">EK Converter V 2.0.0 (Win)</a>'
    mock_urlopen.return_value.__enter__.return_value = mock_response

    emitted = []
    def slot(version, url):
        emitted.append((version, url))
        
    checker.update_available.connect(slot)

    # Test Windows platform
    with patch('sys.platform', 'win32'):
        checker.run()
    
    assert len(emitted) == 1
    assert emitted[0][0] == "2.0.0"
    assert emitted[0][1] == "http://example.com/download/ek_converter_v2.0.0.exe"

@patch('app_core.update_checker.urllib.request.urlopen')
def test_run_no_update(mock_urlopen, checker, qtbot):
    # Mock HTML response with older version
    mock_response = MagicMock()
    mock_response.read.return_value = b'<a class="software" href="/download/ek_converter_v0.9.0.exe">EK Converter V 0.9.0 (Win)</a>'
    mock_urlopen.return_value.__enter__.return_value = mock_response

    emitted = []
    def slot(version, url):
        emitted.append((version, url))
        
    checker.update_available.connect(slot)

    with patch('sys.platform', 'win32'):
        checker.run()
    
    assert len(emitted) == 0

