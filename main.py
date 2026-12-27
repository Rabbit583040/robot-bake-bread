"""Friendly robot baking bread: copy entry image to output."""
import os, shutil
def main():
    here=os.path.dirname(os.path.abspath(__file__))
    out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
    os.makedirs(out,exist_ok=True)
    target=os.path.join(out,"entry.png")
    shutil.copyfile(os.path.join(here,"entry.jpg"),target)
    os.chmod(target,0o644)
    assert 0 < os.path.getsize(target) <= 1048576
if __name__=="__main__":
    main()
