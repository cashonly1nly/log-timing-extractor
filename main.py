import os,re
e=os.getenv
i=e('MAKEFUN_INPUT_DIR','/input')
o=e('MAKEFUN_OUTPUT_DIR','/output')
f,=os.listdir(i)
open(o+'/'+f[:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(i+'/'+f).read())))))