# re-render a frame range, overwriting: python3 redo.py OUT A B
import sys, multiprocessing as mp
import render3 as R
def go(i): R.frame(i / R.FPS).save(f"{sys.argv[1]}/f{i:04d}.jpg", quality=92)
if __name__ == "__main__":
    with mp.Pool(4) as p: p.map(go, range(int(sys.argv[2]), int(sys.argv[3])))
    print("done")
