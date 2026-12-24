"""Caught Red-Pawed: decode the embedded picture (a guilty golden retriever
beside the ruined Christmas dinner, cranberry on its nose, gravy paw prints
on the tablecloth, fake-innocent side-eye) and write it to entry.png.
The image is stored base64 in picture.b64 so the repo stays text-only."""
import base64
import os

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    data = base64.b64decode(open(os.path.join(here, "picture.b64")).read())
    assert data[:2] == b"\xff\xd8", "expected JPEG picture"
    assert len(data) <= 1048576, len(data)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output" if os.path.isdir("/output") else ".")
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "entry.png"), "wb").write(data)
    print(len(data), "bytes written to entry.png")

if __name__ == "__main__":
    main()
