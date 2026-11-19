"""Chạy bằng Python 3 để ghép và kiểm tra gói khôi phục conten."""
from pathlib import Path
import hashlib
import shutil
import tempfile
import zipfile

folder = Path(__file__).resolve().parent
parts = [folder / f"conten-full.zip.part{i:02d}" for i in range(9)]
expected = "7b1c25caabe8ec59f3e1d43f9eaed390419997af7348a32a6199ad300854679d"
target = folder / "conten-full.zip"

def digest(path):
    checksum = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            checksum.update(block)
    return checksum.hexdigest()

def restore():
    if target.exists():
        if digest(target) == expected:
            print("Gói ZIP hiện có đã khớp SHA-256:", target)
            return
        raise SystemExit("Đã có tệp cùng tên khác nội dung. Hãy chuyển tệp đó trước khi chạy tiếp.")
    missing = [part.name for part in parts if not part.is_file()]
    if missing:
        raise SystemExit("Thiếu phần: " + ", ".join(missing))
    with tempfile.NamedTemporaryFile(dir=folder, delete=False) as output:
        temporary = Path(output.name)
    try:
        with temporary.open("wb") as output:
            for part in parts:
                with part.open("rb") as source:
                    shutil.copyfileobj(source, output)
        if digest(temporary) != expected:
            raise SystemExit("SHA-256 khác bản gốc. Hãy kiểm tra các phần đã tải.")
        with zipfile.ZipFile(temporary) as archive:
            if archive.testzip() is not None:
                raise SystemExit("Lỗi toàn vẹn ZIP.")
        temporary.replace(target)
        print("Đã kiểm tra. Giải nén tệp:", target)
    finally:
        if temporary.exists():
            temporary.unlink()

if __name__ == "__main__":
    restore()
