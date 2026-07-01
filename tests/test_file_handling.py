import sys
import os
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from importlib import import_module

mod = import_module("25_file_handling")


class TestWriteFile:
    def test_write_creates_file(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
            path = f.name
        try:
            mod.write_file(path, "test content")
            assert os.path.exists(path)
            with open(path) as f:
                assert f.read() == "test content"
        finally:
            os.unlink(path)

    def test_write_overwrites_existing(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
            path = f.name
            f.write("old content")
        try:
            mod.write_file(path, "new content")
            with open(path) as f:
                assert f.read() == "new content"
        finally:
            os.unlink(path)


class TestReadFile:
    def test_read_existing_file(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
            path = f.name
            f.write("hello world")
        try:
            assert mod.read_file(path) == "hello world"
        finally:
            os.unlink(path)

    def test_read_nonexistent_file(self):
        import pytest

        with pytest.raises(FileNotFoundError):
            mod.read_file("/tmp/nonexistent_file_xyz123.txt")

    def test_write_then_read(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
            path = f.name
        try:
            mod.write_file(path, "round trip")
            assert mod.read_file(path) == "round trip"
        finally:
            os.unlink(path)
