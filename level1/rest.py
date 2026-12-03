import os,sys
sys.argv=['x','/dev/null']
import render2 as R
out=os.path.expanduser('~/l1v2frames'); k=int(os.environ['K']); n=int(R.DUR*R.FPS)
for i in range(k,n,2):
    p=os.path.join(out,f'f{i:04d}.jpg')
    if not os.path.exists(p): R.frame(i/R.FPS).save(p,quality=92)
