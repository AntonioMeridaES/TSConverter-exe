import pytest
import os
import sys

# Ensure the core module can be imported
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.ffmpeg_processor import MediaProcessor, FFmpegWorker

def test_validate_file_valid(tmp_path):
    # Create a temporary valid file
    temp_file = tmp_path / "test_video.mp4"
    temp_file.write_text("dummy content")
    
    # Should not raise an exception
    result = MediaProcessor.validate_file(str(temp_file), ['.mp4'])
    assert result == str(temp_file.resolve())

def test_validate_file_invalid_extension(tmp_path):
    # Create a temporary file with invalid extension
    temp_file = tmp_path / "test_video.txt"
    temp_file.write_text("dummy content")
    
    # Should raise ValueError for invalid extension
    with pytest.raises(ValueError) as excinfo:
        MediaProcessor.validate_file(str(temp_file), ['.mp4', '.avi'])
    assert "Extensión no permitida" in str(excinfo.value)

def test_validate_file_nonexistent():
    # Should raise ValueError for nonexistent file
    with pytest.raises(ValueError) as excinfo:
        MediaProcessor.validate_file("nonexistent_file.mp4", ['.mp4'])
    assert "Archivo inválido o inexistente" in str(excinfo.value)

def test_get_convert_command(mocker, tmp_path):
    # Mock validate_file to just return the input path to avoid creating actual files
    mocker.patch('core.ffmpeg_processor.MediaProcessor.validate_file', return_value="fake_input.mp4")
    
    # Mock sys.frozen and os.name for deterministic tests
    mocker.patch('sys.frozen', False, create=True)
    mocker.patch('imageio_ffmpeg.get_ffmpeg_exe', return_value="ffmpeg_mock_path")
    
    cmd = MediaProcessor.get_convert_command("fake_input.mp4", "fake_output.ts")
    
    assert cmd[0] == "ffmpeg_mock_path"
    assert "-i" in cmd
    assert "fake_input.mp4" in cmd
    assert "fake_output.ts" in cmd
    assert "-c:v" in cmd
    assert "libx264" in cmd
    assert "-f" in cmd
    assert "mpegts" in cmd

def test_parse_time_to_secs():
    # Instantiate without starting thread
    worker = FFmpegWorker([])
    
    # Test valid formats
    assert worker._parse_time_to_secs("00:00:05.50") == 5.5
    assert worker._parse_time_to_secs("00:01:00.00") == 60.0
    assert worker._parse_time_to_secs("01:00:00.00") == 3600.0
    assert worker._parse_time_to_secs("01:30:15.25") == 3600 + 1800 + 15.25
    
    # Test invalid format
    assert worker._parse_time_to_secs("invalid") == 0
    assert worker._parse_time_to_secs("00:00") == 0
